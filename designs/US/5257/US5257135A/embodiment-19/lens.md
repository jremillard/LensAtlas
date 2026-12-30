# Zoom lens, 7 elements, 28.8 to 68.5 mm, f/4.6 to 5.83

- lens: US5257135A/embodiment-19
- source: US5257135A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68.5
- f_number: 4.6 to 5.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 7
elements and 9 aspheric surfaces. The focal length is 28.8 to 68.5 mm at f/4.6 to 5.83. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | not given | 1 | 15.154 | 7 | 36.70921 |
| 2 | 44 | 5.2 | not given | 9.388 | 7.249 | 4 | 44.503023 |
| 3 | 68.5 | 5.83 | not given | 17.164 | 1.5 | 1 | 55.716574 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.499 | 2 | 1.80741 / 31.59 | element 1 |
| 2 | 56.843 | 1.2 | air | asphere |
| 3 | 29.494 | 6 | 1.691 / 54.75 | element 2, asphere |
| 4 | 179.688 | d4 | air | asphere |
| 5 | 248.05 | 1.7 | 1.72 / 54.71 | element 3, asphere |
| 6 | 12.103 | 5.3 | air |  |
| 7 | 25.589 | 2.9 | 1.70055 / 27.58 | element 4, asphere |
| 8 | 57.892 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 16.522 | 4.5 | 1.6968 / 56.47 | element 5, asphere |
| 11 | -30 | 1.3 | 1.70055 / 30.11 | element 6 |
| 12 | -320.581 | 5.3 | air |  |
| 13 | -54.723 | 4 | 1.84666 / 23.82 | element 7, asphere |
| 14 | -319.955 | d14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.4892E-07 | -7.9441E-09 | -6.7699E-12 | 0 | 0 |
| 3 | 0 | -2.3461E-06 | 6.4955E-09 | 2.6292E-12 | 0 | 0 |
| 4 | 0 | -2.3299E-07 | 2.6581E-08 | -6.097E-12 | 0 | 0 |
| 5 | 0 | 1.7919E-05 | -1.3684E-07 | 4.6166E-10 | 1.3383E-12 | 2.2808E-15 |
| 7 | 0 | -4.0149E-05 | 1.3416E-07 | 1.1024E-09 | -7.7077E-12 | 0 |
| 8 | 0 | -5.9924E-05 | 1.2559E-07 | -1.4616E-09 | -2.6664E-12 | 0 |
| 10 | 0 | -5.607E-06 | 8.5473E-08 | -3.0729E-09 | 2.5035E-11 | 0 |
| 13 | 0 | 4.7665E-05 | -5.6217E-08 | -1.6761E-09 | 0 | 0 |
| 14 | 0 | 1.1266E-04 | 1.83E-07 | 2.1481E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 44 | mm | 0.176 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the exponent of A8 at surface 4 as "10^31 11". It is read as 10^-11.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
