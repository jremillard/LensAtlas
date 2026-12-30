# Zoom lens, 17 elements, 29 to 290.01 mm, f/3.5 to 6.3

- lens: US6690519B2/embodiment-3
- source: US6690519B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 290.01
- f_number: 3.5 to 6.3
- half_field_deg: 38.1 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "High-magnification zoom lens system". It has 17
elements and 2 aspheric surfaces. The focal length is 29 to 290.01 mm at f/3.5 to 6.3, with a half
field of 38.1 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 15, at the distance s15 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | s15 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 38.1 | 1.73 | 28.19 | 27.69 | 3.12 | 9.95 | 38.709681 |
| 2 | 84.99 | 5.4 | 13.8 | 31.75 | 14.03 | 13.53 | 4.35 | 4.81 | 73.46051 |
| 3 | 290.01 | 6.3 | 4.1 | 68.46 | 2.5 | 2 | 4.62 | 3.31 | 90.463499 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.547 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 58.563 | 0.59 | air |  |
| 3 | 59.351 | 8.7 | 1.497 / 81.6 | element 2 |
| 4 | 377.853 | 0.2 | air |  |
| 5 | 91.611 | 5.82 | 1.618 / 63.4 | element 3 |
| 6 | 470.826 | d6 | air |  |
| 7 | 412.572 | 0.23 | 1.527 / 43.7 | element 4, asphere |
| 8 | 174.44 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 18.715 | 6.55 | air |  |
| 10 | -53.431 | 0.9 | 1.804 / 46.6 | element 6 |
| 11 | 71.781 | 0.1 | air |  |
| 12 | 35.713 | 5.51 | 1.84666 / 23.8 | element 7 |
| 13 | -41.64 | 1.11 | air |  |
| 14 | -27.213 | 0.9 | 1.816 / 46.6 | element 8 |
| 15 | -1378.747 | d15 | air |  |
| 16 | 23.498 | 4.9 | 1.497 / 81.6 | element 9 |
| 17 | -108.947 | 1.08 | air |  |
| 18 | 52.83 | 2.75 | 1.6968 / 55.5 | element 10 |
| 19 | -841.364 | 0.1 | air |  |
| 20 | 28.546 | 4.84 | 1.48749 / 70.2 | element 11 |
| 21 | -34.777 | 0.9 | 1.80518 / 25.4 | element 12 |
| 22 | 71.541 | d22 | air |  |
| 23 | -37.646 | 3 | 1.80518 / 25.4 | element 13 |
| 24 | -17.278 | 0.9 | 1.804 / 46.6 | element 14 |
| 25 | -197.007 | d25 | air |  |
| 26 | 46.773 | 3.45 | 1.58913 / 61.2 | element 15 |
| 27 | -44.018 | 0.25 | air | asphere |
| 28 | -117.02 | 3.2 | 1.58144 / 40.7 | element 16 |
| 29 | -25.026 | 0.9 | 1.83481 / 42.7 | element 17 |
| 30 | 199.309 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 5.6809E-06 | -1.0451E-08 | 3.1855E-11 | -4.3235E-16 |
| 27 | 0 | 3.1362E-05 | -7.2291E-09 | 4.9945E-10 | -1.5318E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.73 | mm | 0.155 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 84.99 | mm | 0.34 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.48 | mm | 0.294 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 290.01 | mm | 1.16 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 90.56 | mm | 0.362 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 26 is printed as -46.773 and taken as 46.773. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Stop: the patent puts it 0.50 in front of surface 16. s15 is calculated from this and d15.
