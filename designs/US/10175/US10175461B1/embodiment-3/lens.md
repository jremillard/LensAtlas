# Wide-angle lens, 6 elements, 1.912 mm, f/2.2

- lens: US10175461B1/embodiment-3
- source: US10175461B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.912
- f_number: 2.2
- half_field_deg: 72.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens system with
a wide field of view". It has 6 elements and 12 aspheric surfaces. The focal length is 1.912 mm at
f/2.2, with a half field of 72.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 0.877 | 0.272 | 1.544 / 56 | element 1, asphere |
| 3 | 0.517 | 0.668 | air | asphere |
| 4 | -11.987 | 0.244 | 1.65 / 21.4 | element 2, asphere |
| 5 | -11.208 | 0.035 | air | asphere |
| 6 | infinity | 0.002 | air | stop |
| 7 | 2.139 | 0.64 | 1.544 / 56 | element 3, asphere |
| 8 | -1.158 | 0.026 | air | asphere |
| 9 | 3.456 | 0.235 | 1.634 / 23.9 | element 4, asphere |
| 10 | 1.312 | 0.152 | air | asphere |
| 11 | 4.877 | 0.929 | 1.544 / 56 | element 5, asphere |
| 12 | -1.292 | 0.441 | air | asphere |
| 13 | -23.817 | 0.368 | 1.634 / 23.9 | element 6, asphere |
| 14 | 1.373 | 0.251 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.5821 | -4.9534E-02 | -3.6307E-02 | 4.212E-03 | 1.714E-03 | 5.58E-04 | 9.92E-04 |
| 3 | -0.89762 | -3.395E-02 | 1.7464E-01 | 5.4768E-01 | -6.8276E-01 | -2.0195E-01 | 7.8738E-01 |
| 4 | 315.61 | -5.7361E-02 | -1.8207E-01 | 5.2552E-01 | -1.4485E-01 | 1.6793E-01 | 4.6997E-01 |
| 5 | 395.38 | -1.169E-01 | -1.4259E-01 | 1.9392E+00 | -3.2098E-01 | -1.45E+01 | 4.2726E+01 |
| 7 | -3.0513 | -8.8785E-02 | -4.4975E-02 | 1.3814E-02 | -4.7825E-01 | -5.1366E-01 | 1.2106E+00 |
| 8 | -1.5858 | -9.725E-02 | -5.289E-01 | 1.65E-01 | 3.3783E-01 | -4.5128E-02 | -1.3203E+00 |
| 9 | 10.409 | -4.4939E-01 | -2.4826E-02 | -4.2928E-02 | -7.0733E-02 | 2.0579E-01 | 1.2899E-01 |
| 10 | -6.5737 | -1.3627E-01 | 1.2875E-01 | -5.3011E-02 | 3.0473E-02 | -1.3853E-02 | 3.94E-04 |
| 11 | 0.32539 | -6.148E-03 | -1.1717E-02 | 2.6033E-02 | -6.063E-03 | -3.862E-03 | 0 |
| 12 | -0.87525 | 8.5663E-02 | -8.7979E-02 | 6.486E-03 | 6.241E-03 | 7.978E-03 | 0 |
| 13 | 360.82 | -2.7309E-01 | 4.2085E-02 | -6.6069E-02 | 2.0121E-02 | 3.122E-03 | 0 |
| 14 | -9.3767 | -9.5048E-02 | 1.4529E-02 | -3.661E-03 | 2.16E-04 | 6.2E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.912 | mm | 0.00765 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 233.51 | mm | 1.87 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.45 | mm | 0.0276 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.97 | mm | 0.0158 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.02 | mm | 0.0162 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated 236.188), `f_element4` (calculated -3.48392):
  low-Abbe element prints about 1% shorter focal length than the d-line index gives, V=56 elements
  match; consistent with computation near 546-555 nm (no wavelength stated).
