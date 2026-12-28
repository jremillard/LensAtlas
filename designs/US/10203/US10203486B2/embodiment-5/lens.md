# Wide-angle lens, 6 elements, 3.326 mm, f/1.82

- lens: US10203486B2/embodiment-5
- source: US10203486B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.326
- f_number: 1.82
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.326 mm at
f/1.82, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.27333908 | 5.049 | 1.544 / 55.96 | element 1, asphere |
| 2 | 4.620825358 | 7.728 | air | asphere |
| 3 | -6.444926741 | 5.836 | 1.544 / 55.96 | element 2, asphere |
| 4 | -8.700162652 | 0.589 | air | asphere |
| 5 | 18.56520374 | 3.538 | 1.63 / 24.67 | element 3, asphere |
| 6 | -1514.541561 | 3.393 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.96464892 | 4.768 | 1.535 / 56.13 | element 4, asphere |
| 9 | -5.667470544 | 0.582 | air | asphere |
| 10 | -5.196659282 | 1 | 1.643 / 22.47 | element 5, asphere |
| 11 | -49.6050384 | 1.632 | air | asphere |
| 12 | 6.282648769 | 3.329 | 1.535 / 56.13 | element 6, asphere |
| 13 | 47.92012226 | 0.986 | air | asphere |
| 14 | infinity | 1 | 1.517 / 64.13 |  |
| 15 | infinity | 0.996 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -4.485345 | 1.446209E-05 | -4.467507E-08 |
| 2 | -0.1614099 | 2.993064E-05 | -6.940177E-07 |
| 3 | 0 | 4.353085E-04 | 2.584091E-06 |
| 4 | 0 | -5.846935E-05 | 0 |
| 5 | 0 | -1.853708E-04 | 0 |
| 6 | -38.65135 | 1.937483E-04 | 0 |
| 8 | -0.4477662 | 2.219277E-04 | 0 |
| 9 | 0 | 5.432574E-04 | 0 |
| 10 | 0 | 5.527727E-04 | 0 |
| 11 | 0 | 3.759877E-04 | 0 |
| 12 | 0 | -1.846794E-04 | 0 |
| 13 | 0 | 3.373961E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.326 | mm | 0.0133 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.623 | mm | 0.077 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -528.028 | mm | 4.22 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 28.941 | mm | 0.232 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.024 | mm | 0.0562 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.043 | mm | 0.0723 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.098 | mm | 0.105 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -517.882): printed -528.028 is at the 555 nm reference
  wavelength (the nearly afocal thick element gives about -527 there); d-line index gives -517.9.
