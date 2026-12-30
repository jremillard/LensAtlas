# Zoom lens, 7 elements, 39.144 to 101.899 mm, f/4.6

- lens: US5576891A/embodiment-2-lens-table-32
- source: US5576891A
- example: Embodiment 2 lens table 32, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.144 to 101.899
- f_number: 4.6
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
3 aspheric surfaces. The focal length is 39.144 to 101.899 mm at f/4.6, with a half field of 28.4 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.144 | 4.6 | 28.4 | 15.69 | 7.004147 |
| 2 | 63.142 | not given | not given | 7.55 | 30.276329 |
| 3 | 101.899 | not given | 12 | 2.5 | 67.860831 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.487 | 2.18 | 1.56732 / 42.84 | element 1 |
| 2 | 34.102 | 1.43 | air |  |
| 3 | -17.955 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 15.669 | 3.58 | 1.58913 / 61.25 | element 3 |
| 5 | -21.711 | 1.45 | air |  |
| 6 | 59.65 | 3.37 | 1.58313 / 59.46 | element 4 |
| 7 | -18.281 | 0.5 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -129.2 | 3.33 | 1.702 / 40.2 | element 5, asphere |
| 10 | -22.505 | 2.64 | air | asphere |
| 11 | -13.068 | 1.5 | 1.7433 / 49.22 | element 6 |
| 12 | -430.928 | 2.5 | air |  |
| 13 | -24.78 | 1.8 | 1.48749 / 70.44 | element 7 |
| 14 | -48.116 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.4388 | 4.76022E-06 | -1.64739E-07 | 4.38222E-09 | -5.48323E-11 |
| 9 | -62.65354 | 1.52319E-05 | 1.76511E-07 | -1.40022E-09 | 1.54275E-11 |
| 10 | 0.27526 | -5.56274E-06 | 7.50615E-08 | -2.48742E-09 | 1.65569E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.144 | mm | 0.157 | printed | lens table of Embodiment 2 lens table 32 in text.md |
| f_2 | focal length | position 2 | 63.142 | mm | 0.253 | printed | lens table of Embodiment 2 lens table 32 in text.md |
| f_3 | focal length | position 3 | 101.899 | mm | 0.408 | printed | lens table of Embodiment 2 lens table 32 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
