# Telephoto lens, 6 elements, 12.01 mm, f/2.61

- lens: US10698178B2/embodiment-6
- source: US10698178B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.01
- f_number: 2.61
- half_field_deg: 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 12.01 mm at f/2.61, with a half field of 11.7 degrees.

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
- Half field: 11.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 0.628 | 1.545 / 56.1 | element 1, asphere |
| 2 | 13.716 | 0.184 | air | asphere |
| 3 | 3.18 | 2.265 | 1.544 / 56 | element 2, asphere |
| 4 | 64.001 | 0.056 | air | asphere |
| 5 | infinity | 0.383 | air | stop |
| 6 | -6.374 | 0.469 | 1.614 / 26 | element 3, asphere |
| 7 | 2.997 | 0.055 | air | asphere |
| 8 | 2.233 | 0.664 | 1.544 / 56 | element 4, asphere |
| 9 | 4.693 | 0.426 | air | asphere |
| 10 | -13.786 | 0.35 | 1.582 / 30.2 | element 5, asphere |
| 11 | 4.006 | 0.055 | air | asphere |
| 12 | 3.414 | 0.683 | 1.66 / 20.4 | element 6, asphere |
| 13 | -73.818 | 1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 4.373 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.052 | -1.3881E-03 | 3.0109E-03 | -2.0246E-03 | 5.852E-04 | -8.4507E-05 | 6.0072E-06 | -1.7267E-07 |
| 2 | -6.128 | 8.2259E-04 | 3.1808E-03 | -3.4196E-03 | 1.2262E-03 | -2.0454E-04 | 1.6159E-05 | -4.9441E-07 |
| 3 | 0.042987 | -7.7639E-05 | 1.694E-03 | -2.3969E-03 | 9.6187E-04 | -1.8244E-04 | 1.7861E-05 | -8.084E-07 |
| 4 | -99 | 9.2419E-03 | -8.9891E-03 | 6.0583E-04 | 2.3046E-03 | -9.7044E-04 | 1.361E-04 | -5.4835E-06 |
| 6 | -33.178 | 1.1189E-01 | -1.6062E-01 | 1.2846E-01 | -5.8813E-02 | 1.5904E-02 | -2.4497E-03 | 1.7027E-04 |
| 7 | 3.3649 | 2.3904E-01 | -4.5622E-01 | 3.9655E-01 | -1.6986E-01 | 2.4344E-02 | 7.3738E-03 | -2.9829E-03 |
| 8 | 1.2966 | 7.7407E-02 | -2.5759E-01 | 2.4742E-01 | -9.2435E-02 | -1.0941E-02 | 2.0241E-02 | -4.8935E-03 |
| 9 | 6.6973 | -1.0326E-01 | 1.3452E-01 | -1.3739E-01 | 1.8599E-01 | -1.8498E-01 | 9.1456E-02 | -1.6453E-02 |
| 10 | 99 | -3.3465E-02 | -1.402E-02 | 1.3049E-01 | -1.8136E-01 | 1.0319E-01 | -2.7486E-02 | 3.175E-03 |
| 11 | -91.796 | 2.0618E-01 | -2.8604E-01 | 1.2792E-01 | 1.3263E-01 | -1.9465E-01 | 8.7264E-02 | -1.3526E-02 |
| 12 | -8.7596 | 4.6125E-02 | 7.8007E-03 | -2.7152E-01 | 4.6307E-01 | -3.421E-01 | 1.1878E-01 | -1.5858E-02 |
| 13 | -99 | -2.7153E-02 | 4.7392E-02 | -1.0879E-01 | 1.1983E-01 | -6.838E-02 | 1.9541E-02 | -2.2191E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.01 | mm | 0.048 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 63.92 | mm | 0.511 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.07 | mm | 0.0486 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.26 | mm | 0.0261 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.15 | mm | 0.0572 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.29 | mm | 0.0423 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.96 | mm | 0.0397 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
