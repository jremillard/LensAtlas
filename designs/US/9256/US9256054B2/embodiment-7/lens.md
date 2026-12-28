# Miniature camera lens, 6 elements, 2.87 mm, f/2.2

- lens: US9256054B2/embodiment-7
- source: US9256054B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.2
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.87 mm at f/2.2,
with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.69 | 0.35 | 1.603 / 38 | element 1, asphere |
| 2 | 2.239 | 0.14 | air | asphere |
| 3 | infinity | -0.1 | air | stop |
| 4 | 1.725 | 0.295 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.638 | 0.05 | air | asphere |
| 6 | 1.891 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.423 | 0.152 | air | asphere |
| 8 | 5.653 | 0.34 | 1.53 / 55.8 | element 4, asphere |
| 9 | -4.093 | 0.321 | air | asphere |
| 10 | -2.659 | 0.271 | 1.65 / 21.4 | element 5, asphere |
| 11 | -9.136 | 0.035 | air | asphere |
| 12 | 1.188 | 0.621 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.076 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.11309 | -8.2804E-02 | 5.9853E-02 | -3.0258E-01 | 8.4371E-01 | -8.1464E-01 | 2.9344E-01 | 0 |
| 2 | 5.7714 | -1.4747E-01 | -4.2938E-01 | 1.1543E+00 | 1.8512E-01 | -2.9735E+00 | 2.5139E+00 | 0 |
| 4 | 2.759 | 5.2184E-02 | -3.8874E-01 | -5.4972E-02 | 2.1456E+00 | -2.7058E+00 | -2.7188E+00 | 0 |
| 5 | -16.899 | -9.7362E-02 | 1.3827E-01 | -2.7835E+00 | 4.0605E+00 | 1.2499E+00 | -5.9124E+00 | 0 |
| 6 | -3.7395 | -4.5704E-01 | 8.6975E-02 | -6.6119E-01 | -1.7108E+00 | 1.1536E+01 | -1.0592E+01 | 0 |
| 7 | -5.936 | -9.5803E-02 | 2.6059E-01 | -2.7312E+00 | 1.0185E+01 | -1.6336E+01 | 1.0784E+01 | 0 |
| 8 | 18.43 | 5.5964E-02 | -1.98E-01 | 1.341E+00 | -3.2194E+00 | 8.0766E-02 | 8.5715E+00 | -8.7905E+00 |
| 9 | -23.484 | 3.4542E-02 | -6.6678E-01 | 2.6922E+00 | -5.0499E+00 | 5.125E+00 | -2.1027E+00 | 0 |
| 10 | -43.093 | 4.7119E-01 | -2.5723E+00 | 8.4665E+00 | -2.2554E+01 | 3.7861E+01 | -3.4699E+01 | 1.2833E+01 |
| 11 | -1 | -4.0546E-01 | 1.8772E+00 | -5.5922E+00 | 9.0062E+00 | -8.1076E+00 | 3.7736E+00 | -7.0207E-01 |
| 12 | -20.361 | -5.7968E-01 | 3.0427E-01 | -5.9857E-02 | 5.9024E-03 | 6.7336E-03 | 3.6871E-04 | -1.7389E-03 |
| 13 | -5.7376 | -2.5417E-01 | 1.5164E-01 | -6.1027E-02 | 8.7582E-03 | 4.9373E-04 | -1.2638E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.22 | mm | 0.0738 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.71 | mm | 0.0457 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.25 | mm | 0.09 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.53 | mm | 0.0362 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 23.01 | mm | 0.184 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
