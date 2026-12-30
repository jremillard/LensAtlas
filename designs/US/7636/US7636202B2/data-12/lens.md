# Zoom lens, 4 elements, 5.358 to 15.669 mm, f/3.33 to 5.7

- lens: US7636202B2/data-12
- source: US7636202B2
- example: Numerical Data 12, TABLE-US-00035 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.358 to 15.669
- f_number: 3.33 to 5.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 4 elements and 3 aspheric surfaces. The focal length is 5.358 to
15.669 mm at f/3.33 to 5.7. The table gives 3 positions.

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
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 5.358 | 3.33 | 11.78 | 7.78 |
| 2 | 10.585 | 4.53 | 4.07 | 12.15 |
| 3 | 15.669 | 5.7 | 1.5 | 16.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.91 | 1.05 | 1.7432 / 49.34 | element 1 |
| 2 | 3.901 | 1.8 | air | asphere |
| 3 | 6.598 | 1.74 | 2.0033 / 28.27 | element 2 |
| 4 | 10.102 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.005 | 4 | 1.497 / 81.61 | element 3, asphere |
| 7 | -6.224 | 1.2 | 1.68893 / 31.07 | element 4 |
| 8 | -26.605 | d8 | air | asphere |
| 9 | infinity | 0.76 | 1.57441 / 62.84 |  |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.868 | 9.04885E-04 | 1.0627E-05 | 2.60847E-07 | 0 |
| 6 | -0.136 | -6.47187E-05 | -4.94017E-07 | 5.38159E-06 | -5.22063E-07 |
| 8 | 0 | 2.69143E-03 | 1.32771E-04 | 2.74676E-05 | -8.1977E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.358 | mm | 0.0214 | printed | TABLE-US-00035 or the text next to it |
| f_2 | focal length | position 2 | 10.585 | mm | 0.0423 | printed | TABLE-US-00035 or the text next to it |
| f_3 | focal length | position 3 | 15.669 | mm | 0.0627 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 8, A8. The table gives -2.74676E-05, and this file uses 2.74676E-05
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 15 times smaller, and over the field about 15 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the text prints this height.
