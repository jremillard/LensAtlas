# Zoom lens, 5 elements, 39.2 to 106.9 mm, f/3.7 to 10.1

- lens: US5777800A/example-3
- source: US5777800A
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 106.9
- f_number: 3.7 to 10.1
- half_field_deg: 28.15 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 39.2 to 106.9 mm at f/3.7 to 10.1, with a half field of 28.15 to 11.45
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.2 | 3.7 | 28.15 | 17.49 | 8.158994 |
| 2 | 64.6 | 6.1 | 18.45 | 9.3 | 32.145063 |
| 3 | 106.9 | 10.1 | 11.45 | 4.3 | 72.082639 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 79.248 | 1.2 | air |  |
| 3 | 21.137 | 2 | 1.583 / 30 | element 2, asphere |
| 4 | 20.401 | 5.16 | air | asphere |
| 5 | 77.795 | 6 | 1.51633 / 64.1 | element 3 |
| 6 | -14.407 | d6 | air |  |
| 7 | -35.549 | 3.4 | 1.497 / 56 | element 4, asphere |
| 8 | -23.052 | 4.95 | air | asphere |
| 9 | -11.141 | 1.5 | 1.713 / 53.9 | element 5 |
| 10 | -38.735 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.91122 | -5.6656E-05 | -9.7061E-07 | -4.6257E-09 | 0 | 0 |
| 4 | 0.30361 | 1.1365E-05 | -7.0899E-07 | -2.1974E-10 | 0 | 0 |
| 7 | -0.93396 | 5.1969E-05 | 1.3581E-07 | 1.6289E-09 | -2.2552E-11 | 1.8609E-13 |
| 8 | 3.5115E-04 | -2.7714E-07 | -2.8E-08 | -4.8353E-10 | -4.9531E-12 | -3.5276E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 64.6 | mm | 0.258 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.2 | mm | 0.129 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 106.9 | mm | 0.428 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.2 | mm | 0.289 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 7 is printed as 35.549 and taken as -35.549. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
- Stop: the text puts it behind the first lens group (surface 6), but does not print the distance.
