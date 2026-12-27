# Camera lens, 5 elements, 5.607 mm

- lens: US10816757B2/embodiment-4
- source: US10816757B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.607
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 4 aspheric surfaces. The focal length is 5.607 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.54684166 | 3.462 | 1.76181 / 26.5988 | element 1, conic |
| 2 | 3.365666076 | 2.897 | air | conic |
| 3 | 4.540137658 | 2.899 | 1.788 / 47.4726 | element 2, asphere |
| 4 | -42.08400044 | 0.205 | air | asphere |
| 5 | infinity | 1.571 | air | stop |
| 6 | -2.716129422 | 1.481 | 1.5112 / 56.8 | element 3, asphere |
| 7 | -2.799480052 | 0.2 | air | asphere |
| 8 | 5.808840913 | 3.523 | 1.66672 / 48.4005 | element 4, conic |
| 9 | -4.168999147 | 0.001 | air | conic |
| 10 | -4.168999147 | 1.86 | 1.92285 / 18.8915 | element 5, conic |
| 11 | 17.58035607 | 0.401 | air | conic |
| 12 | infinity | 0.61 | air |  |
| 13 | infinity | 0.889 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1 | 4.782199E-04 | 1.063728E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | -1 | 6.522352E-04 | 5.925744E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | -2.09379 | 1.517528E-02 | -6.544566E-02 | 7.18485E-02 | -4.315758E-02 | 1.414412E-02 | -2.376358E-03 | 1.587262E-04 |
| 7 | -1.2098885 | 6.351218E-03 | -5.690997E-03 | 3.039744E-03 | -9.817291E-04 | 1.88715E-04 | -1.935029E-05 | 8.082645E-07 |
| 8 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6067 | mm | 0.0224 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.58732 | mm | 0.0607 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.32696 | mm | 0.0426 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.4187 | mm | 0.283 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.22484 | mm | 0.0338 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.4741 | mm | 0.0278 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element5` (calculated -3.50762). The patent means something else, or the number was misread.
