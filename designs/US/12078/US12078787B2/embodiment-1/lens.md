# Telephoto lens, 5 elements, 22.71 mm, f/3.06

- lens: US12078787B2/embodiment-1
- source: US12078787B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.71
- f_number: 3.06
- half_field_deg: 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 22.71 mm at
f/3.06, with a half field of 8.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.703 | 2.231 | 1.545 / 56.1 | element 1, asphere |
| 2 | -95.402 | 0.08 | air | asphere |
| 3 | 78.004 | 2.457 | 1.544 / 56 | element 2, asphere |
| 4 | -27.78 | 0.03 | air | asphere |
| 5 | infinity | 0.387 | air | stop |
| 6 | -313.761 | 2.372 | 1.639 / 23.5 | element 3, asphere |
| 7 | 7.113 | 1.516 | air | asphere |
| 8 | -3.495 | 1.564 | 1.544 / 56 | element 4, asphere |
| 9 | -3.613 | 0.1 | air | asphere |
| 10 | 18.77 | 1.294 | 1.66 / 20.4 | element 5, asphere |
| 11 | 23.959 | 12 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.039 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.36678 | 7.3603E-05 | -1.1731E-06 | -1.012E-06 | 2.181E-07 | -1.3861E-08 | 3.7793E-10 |
| 2 | -99 | -6.028E-04 | 1.2844E-04 | -4.1275E-06 | -8.2529E-07 | 7.4193E-08 | -1.6156E-09 |
| 3 | -4.4461 | -8.7379E-04 | 1.954E-04 | -5.9162E-06 | -1.6707E-06 | 1.4912E-07 | -3.716E-09 |
| 4 | -19.072 | -1.9691E-03 | 9.506E-04 | -1.9048E-04 | 1.8871E-05 | -9.4955E-07 | 1.8997E-08 |
| 6 | 50 | -2.5989E-03 | 1.0569E-03 | -2.5625E-04 | 3.1174E-05 | -1.8605E-06 | 4.3294E-08 |
| 7 | -0.12611 | -1.162E-03 | 4.2648E-04 | -2.101E-04 | 3.5777E-05 | -2.4842E-06 | 5.4012E-08 |
| 8 | 0.026855 | 8.2801E-03 | -2.2769E-04 | -1.3108E-04 | 3.4564E-05 | -2.8836E-06 | 9.34E-08 |
| 9 | -2.146 | 1.6109E-03 | -2.9285E-04 | -1.0431E-05 | 6.5781E-06 | -6.2864E-07 | 2.2029E-08 |
| 10 | 24.743 | -3.7776E-03 | 2.0065E-04 | -1.0395E-05 | -1.7282E-06 | 2.3611E-07 | -8.6889E-09 |
| 11 | 11.381 | -5.9684E-03 | 7.6609E-04 | -9.4807E-05 | 7.4811E-06 | -3.3277E-07 | 6.5053E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.71 | mm | 0.0908 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.75 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 37.96 | mm | 0.304 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.86 | mm | 0.0869 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 53.6 | mm | 0.429 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 119.47 | mm | 0.956 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
