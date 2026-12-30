# Zoom lens, 6 elements, 7.73 to 14.52 mm, f/2.82 to 4.06

- lens: US7663809B2/embodiment-2
- source: US7663809B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.73 to 14.52
- f_number: 2.82 to 4.06
- half_field_deg: 32.2 to 17.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Digital Imaging Co., Ltd. from the patent "Compact zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 7.73 to 14.52 mm at f/2.82 to 4.06, with a
half field of 32.2 to 17.88 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.82 | 32.205 | 14.58 | 5.87 | 4.07 | 0.904611 |
| 2 | 14.52 | 4.06 | 17.875 | 5.55 | 14.05 | 2.28 | 0.902612 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.333 | 1 | 1.8047 / 41 | element 1, asphere |
| 2 | 6.79 | 1.93 | air | asphere |
| 3 | 10.808 | 1.95 | 1.84666 / 23.8 | element 2 |
| 4 | 29.593 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 6.209 | 2 | 1.58332 / 59.1 | element 3, asphere |
| 7 | -29.153 | 0.15 | air | asphere |
| 8 | 15.024 | 1.77 | 1.883 / 40.8 | element 4 |
| 9 | -6.658 | 0.7 | 1.68893 / 31.2 | element 5 |
| 10 | 4.177 | d10 | air |  |
| 11 | 21.804 | 2.25 | 1.5168 / 64.2 | element 6 |
| 12 | -21.804 | d12 | air |  |
| 13 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 110.3671 | -5.72E-05 | 3.94E-06 | -7.32E-08 | 5.28E-10 |
| 2 | -1 | 9.87E-05 | 7.64E-06 | -1.29E-07 | 1.36E-09 |
| 6 | -1 | -1.09E-04 | -2.73E-06 | -4.05E-08 | 0 |
| 7 | -19.2463 | 2.88E-04 | 3.43E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 14.52 | mm | 0.0581 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent has three positions. The column of spaces for the telephoto position repeats the one
  for the wide-angle position, which is a misprint, so the third position is left out.
