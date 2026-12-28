# Camera lens, 7 elements, 12 mm, f/2.54

- lens: US11137577B2/embodiment-8
- source: US11137577B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2.54
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
imaging apparatus and electronic device". It has 7 elements and 12 aspheric surfaces. The focal
length is 12 mm at f/2.54, with a half field of 12.4 degrees.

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
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.148 | 2.899 | 1.542 / 62.9 | element 1, asphere |
| 2 | 206.946 | 0.194 | air | asphere |
| 3 | infinity | 0.178 | air | stop |
| 4 | -7.495 | 0.25 | 1.614 / 26 | element 2, asphere |
| 5 | 3.313 | 0.034 | air | asphere |
| 6 | 2.177 | 0.454 | 1.544 / 56 | element 3, asphere |
| 7 | 3.294 | 0.84 | air | asphere |
| 8 | 75.987 | 0.25 | 1.65 / 21.8 | element 4, asphere |
| 9 | 2.248 | 0.04 | 1.485 / 53.2 | element 5, asphere |
| 10 | 2.583 | 0.614 | 1.669 / 19.5 | element 6, asphere |
| 11 | -5.175 | 0.4 | air | asphere |
| 12 | -3.445 | 0.167 | 1.614 / 26 | element 7, asphere |
| 13 | -9.787 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 4.072 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.072726 | -1.8689E-03 | 6.9078E-04 | -3.7803E-04 | 9.7272E-05 | -1.4716E-05 | 1.1484E-06 | -4.2112E-08 |
| 2 | 99 | 1.7021E-02 | -1.7362E-02 | 7.3085E-03 | -1.106E-03 | -2.6947E-04 | 1.1919E-04 | -1.1779E-05 |
| 4 | -20.76 | 2.1166E-01 | -3.5479E-01 | 3.1526E-01 | -1.6989E-01 | 5.4707E-02 | -9.6509E-03 | 7.1922E-04 |
| 5 | 3.5289 | 2.245E-01 | -1.6425E-01 | -2.6428E-01 | 5.0812E-01 | -3.4441E-01 | 1.0767E-01 | -1.3102E-02 |
| 6 | 0.76792 | -7.5722E-02 | 3.5254E-01 | -7.8849E-01 | 8.3743E-01 | -4.6737E-01 | 1.3476E-01 | -1.6012E-02 |
| 7 | 3.9167 | -1.1167E-01 | 2.0624E-01 | -3.1035E-01 | 3.183E-01 | -2.0869E-01 | 8.1594E-02 | -1.3828E-02 |
| 8 | 99 | 9.8487E-03 | 2.4847E-02 | -7.0823E-02 | 7.38E-02 | -4.1407E-02 | 1.2578E-02 | -1.5708E-03 |
| 9 | -43.291 | 4.0795E-01 | -2.3424E-02 | -3.847E-01 | 2.7238E-01 | -1.0552E-01 | 3.2869E-02 | -5.428E-03 |
| 10 | -3.333 | 7.2518E-02 | 5.2023E-01 | -9.7297E-01 | 7.181E-01 | -3.109E-01 | 8.2092E-02 | -1.0054E-02 |
| 11 | -38.878 | -8.4238E-03 | 5.3832E-02 | -9.5161E-02 | 8.0738E-02 | -3.9683E-02 | 1.0145E-02 | -1.0174E-03 |
| 12 | 1.7105 | 4.0607E-02 | -4.9107E-02 | 5.412E-03 | 9.4387E-04 | 0 | 0 | 0 |
| 13 | 9.617 | 6.0391E-03 | -3.889E-02 | 1.2651E-02 | -1.1601E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.86 | mm | 0.0469 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.32 | mm | 0.0826 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00028 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.75 | mm | 0.07 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
