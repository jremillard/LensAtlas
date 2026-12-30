# Zoom lens, 6 elements, 5.8 to 16.7 mm, f/3.6 to 3.66

- lens: US6853807B2/example-2
- source: US6853807B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 16.7
- f_number: 3.6 to 3.66
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 6 elements and 5 aspheric surfaces. The focal length is 5.8 to 16.7 mm at
f/3.6 to 3.66. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 3.6 | not given | 22.033 | 7.034 | 3.125 | 1.053632 |
| 2 | 11.6 | 3.6 | not given | 8.278 | 16.244 | 7.669 | 1.09372 |
| 3 | 16.7 | 3.66 | not given | 0.6 | 14.414 | 17.177 | 1.098666 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.725 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 13.872 | 1.41 | air | asphere |
| 3 | infinity | 7 | 1.84666 / 23.82 |  |
| 4 | infinity | d4 | air |  |
| 5 | 6.771 | 2.562 | 1.7545 / 51.57 | element 2 |
| 6 | 35.072 | 0.6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 18.236 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 9 | 8.198 | d9 | air | asphere |
| 10 | 39.487 | 2.334 | 1.4931 / 83.58 | element 4 |
| 11 | -13.184 | d11 | air |  |
| 12 | 21.757 | 0.8 | 1.84666 / 23.82 | element 5 |
| 13 | 9.428 | 0.175 | air |  |
| 14 | 10.828 | 2.272 | 1.50467 / 59.44 | element 6 |
| 15 | -70.639 | 1.665 | air | asphere |
| 16 | infinity | 2 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.977E-04 | 4.8251E-06 | -1.3574E-07 | 8.2447E-10 |
| 2 | 0 | 1.2088E-04 | 3.7656E-06 | 2.3199E-07 | -7.3492E-09 |
| 8 | 0 | 5.3711E-04 | 2.209E-05 | -4.8503E-06 | 2.1033E-07 |
| 9 | 0 | 1.4617E-03 | 8.4785E-05 | -9.723E-06 | -1.8581E-07 |
| 15 | 0 | 1.1315E-03 | -5.8783E-05 | 6.3291E-06 | -1.8581E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.7 | mm | 0.0668 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as 6.671 and taken as 6.771. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
