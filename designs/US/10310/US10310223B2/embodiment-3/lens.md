# Miniature camera lens, 6 elements, 8.63 mm, f/2.06

- lens: US10310223B2/embodiment-3
- source: US10310223B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.63
- f_number: 2.06
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.63 mm at f/2.06, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.64 | air | stop |
| 2 | 3.473 | 2.3 | 1.544 / 55.9 | element 1, asphere |
| 3 | -19.872 | 0.37 | air | asphere |
| 4 | -6.91 | 0.666 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.777 | 0.1 | air | asphere |
| 6 | 17.185 | 1.061 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.085 | 0.593 | air | asphere |
| 8 | 24.93 | 2.267 | 1.639 / 23.3 | element 4, asphere |
| 9 | -9.492 | 0.049 | air | asphere |
| 10 | 17.721 | 0.859 | 1.544 / 55.9 | element 5, asphere |
| 11 | 10.729 | 0.271 | air | asphere |
| 12 | 8.938 | 0.667 | 1.515 / 56.5 | element 6, asphere |
| 13 | 5.11 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15589 | -6.5866E-04 | -1.1264E-04 | -1.8601E-05 | -4.0845E-06 | -2.1278E-07 | 0 | 0 |
| 3 | 76.817 | -4.3804E-03 | 3.0152E-03 | -1.3542E-03 | 3.2575E-04 | -2.6868E-05 | 0 | 0 |
| 4 | -51.277 | -1.3921E-02 | 1.7833E-02 | -8.8032E-03 | 2.5532E-03 | -3.3934E-04 | 1.7425E-05 | 0 |
| 5 | -18.012 | 1.8068E-02 | -7.4542E-03 | 2.6306E-03 | -1.0731E-03 | 3.5687E-04 | -4.0065E-05 | 0 |
| 6 | -90 | 1.3584E-02 | -2.3595E-02 | 9.8476E-03 | -3.3212E-03 | 7.3769E-04 | -7.4035E-05 | 0 |
| 7 | -1.0105 | -2.5471E-02 | 9.2955E-03 | -3.6478E-03 | 9.1094E-04 | -8.5147E-05 | 0 | 0 |
| 8 | 83.53 | 3.5914E-03 | 2.4154E-03 | -4.2762E-04 | -2.3328E-05 | 1.3365E-05 | 0 | 0 |
| 9 | -90 | -4.3782E-02 | 3.3141E-02 | -1.6125E-02 | 4.6329E-03 | -7.8948E-04 | 7.3402E-05 | -2.7923E-06 |
| 10 | -7.7236 | -3.9535E-02 | 2.6957E-02 | -1.1274E-02 | 2.2209E-03 | -2.3898E-04 | 1.3363E-05 | -1.9029E-07 |
| 11 | -57.951 | -2.5758E-02 | 1.5356E-02 | -2.433E-03 | -2.8785E-04 | 1.3967E-04 | -1.6873E-05 | 6.9976E-07 |
| 12 | -46.351 | -6.7973E-02 | 3.131E-02 | -7.0514E-03 | 9.347E-04 | -7.1881E-05 | 2.9242E-06 | -4.7716E-08 |
| 13 | -5.8199 | -4.9176E-02 | 1.507E-02 | -3.3436E-03 | 4.1065E-04 | -3.0047E-05 | 2.1401E-06 | -1.0067E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.63 | mm | 0.0345 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.25 | mm | 0.114 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.7 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.05 | mm | 0.0884 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -52.27 | mm | 0.418 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -24.64 | mm | 0.197 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
