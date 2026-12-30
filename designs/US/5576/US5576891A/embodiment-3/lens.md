# Zoom lens, 7 elements, 39.151 to 101.901 mm, f/4.6

- lens: US5576891A/embodiment-3
- source: US5576891A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.151 to 101.901
- f_number: 4.6
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.151 to 101.901 mm at f/4.6, with a half field of 28.3
to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.151 | 4.6 | 28.3 | 16.27 | 7.765538 |
| 2 | 63.159 | not given | not given | 7.77 | 32.552617 |
| 3 | 101.901 | not given | 12 | 2.5 | 72.552222 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.487 | 2 | 1.62004 / 36.3 | element 1 |
| 2 | 34.505 | 1.86 | air |  |
| 3 | -16.948 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 29.671 | 0.1 | air |  |
| 5 | 29.521 | 4.72 | 1.58913 / 61.25 | element 3 |
| 6 | -20.948 | 0.1 | air | asphere |
| 7 | 44.524 | 3.95 | 1.48749 / 70.44 | element 4 |
| 8 | -15.815 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -42.67 | 2.85 | 1.7859 / 43.93 | element 5 |
| 11 | -19.485 | 2.33 | air |  |
| 12 | -18.058 | 1.5 | 1.713 / 53.94 | element 6 |
| 13 | -337.171 | 3.82 | air |  |
| 14 | -15.598 | 1.5 | 1.48749 / 70.44 | element 7 |
| 15 | -42.133 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -2.13335 | 8.41416E-06 | 1.69615E-07 | 2.1728E-09 | 1.09826E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.151 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 63.159 | mm | 0.253 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.901 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
