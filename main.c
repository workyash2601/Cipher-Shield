#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void process_file(const char *input_path, const char *output_path, const char *key) {
    FILE *fin = fopen(input_path, "rb");  
    FILE *fout = fopen(output_path, "wb"); 
    
    if (!fin || !fout) {
        printf("Error: Could not open files.");
        return;
    }

    int key_len = strlen(key);
    int ch, i = 0;

    while ((ch = fgetc(fin)) != EOF) {
        fputc(ch ^ key[i % key_len], fout);
        i++; 
    }

    fclose(fin);
    fclose(fout);
    printf("Task completed successfully.\n");
}

int main() {

    setbuf(stdout, NULL); // Disables buffering for output
    setbuf(stdin, NULL);  // Disables buffering for input
    
    char source[20], target[20], key[20];

    printf("Enter source file name: ");
    scanf("%s", source);
    printf("Enter output file name: ");
    scanf("%s", target);
    printf("Enter encryption key: ");
    scanf("%s", key);

    process_file(source, target, key);

    return 0;
}