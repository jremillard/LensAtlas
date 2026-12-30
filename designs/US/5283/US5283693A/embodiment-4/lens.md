# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8

- lens: US5283693A/embodiment-4
- source: US5283693A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 6.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 6.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 25.194 | 44.244606 |
| 2 | 50 | 5.6 | not given | 12.185 | 53.613271 |
| 3 | 68 | 6.8 | not given | 3.33 | 65.659608 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4926.347 | 1.54 | 1.6779 / 53.38 | element 1 |
| 2 | 16.984 | 4.143 | air | asphere |
| 3 | 22.506 | 3.955 | 1.765 / 46.25 | element 2 |
| 4 | 45.596 | d4 | air |  |
| 5 | 14.789 | 5.598 | 1.51728 / 69.43 | element 3, asphere |
| 6 | -248.29 | 6.038 | air |  |
| 7 | -173.893 | 2.52 | 1.8335 / 21 | element 4, asphere |
| 8 | 132.522 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.4772 | -1.9835E-05 | -6.6077E-09 | -9.1491E-10 |
| 5 | 0.2911 | -1.9849E-05 | 5.9001E-08 | -1.4707E-09 |
| 7 | 0 | 9.8005E-06 | -3.7611E-07 | -1.9401E-09 |
| 8 | 0 | 6.642E-05 | -3.5319E-08 | -1.1571E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the index of surface 5 is printed as 1.50728 and taken as 1.51728. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
