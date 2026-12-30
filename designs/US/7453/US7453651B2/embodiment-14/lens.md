# Zoom lens, 6 elements, 5.74 to 16.31 mm, f/2.85 to 5.4

- lens: US7453651B2/embodiment-14
- source: US7453651B2
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.74 to 16.31
- f_number: 2.85 to 5.4
- half_field_deg: 39.41 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 6 aspheric surfaces. The focal length is 5.74 to 16.31 mm at f/2.85 to 5.4, with
a half field of 39.41 to 16 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.74 | 2.85 | 39.41 | 11.12 | 7.87 | 0.55 | 0.507568 |
| 2 | not given | 3.8 | 25.48 | 5.28 | 9.31 | 2.5 | 0.486938 |
| 3 | 16.31 | 5.4 | 16.005 | 1.85 | 11.19 | 5.96 | 0.469474 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 1 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 4.926 | 1.96 | air | asphere |
| 3 | 8.078 | 1.32 | 1.92286 / 20.88 | element 2 |
| 4 | 13.252 | d4 | air |  |
| 5 | 6.802 | 1.54 | 1.5924 / 68.3 | element 3, asphere |
| 6 | -9.234 | 1.21 | air | asphere |
| 7 | -12.652 | 0.67 | 2.0816 / 30.38 | element 4 |
| 8 | 18.85 | 0.45 | air |  |
| 9 | 32.351 | 1.3 | 1.51823 / 58.96 | element 5 |
| 10 | -5.72 | d10 | air |  |
| 11 | -44.329 | 1.09 | 1.5247 / 56.24 | element 6, asphere |
| 12 | 19.649 | d12 | air | asphere |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.63151E-03 | -1.00502E-04 | 3.37683E-06 | -6.06524E-08 | 4.67277E-10 |
| 2 | 0 | 1.26724E-03 | -6.61339E-05 | -5.52541E-06 | 4.08824E-07 | -1.04791E-08 |
| 5 | 0 | -7.13781E-04 | -6.17511E-06 | -8.38866E-07 | 0 | 0 |
| 6 | 0 | 7.31634E-04 | -1.08828E-05 | 1.86923E-08 | 0 | 0 |
| 11 | 0 | -1.00779E-02 | -8.46732E-04 | 2.95944E-04 | -4.01892E-05 | 1.78577E-06 |
| 12 | 0 | -1.11873E-02 | 3.39987E-04 | 2.60776E-05 | -5.33907E-06 | 2.1427E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.74 | mm | 0.023 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 16.31 | mm | 0.0652 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
