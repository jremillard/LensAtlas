# Zoom lens, 7 elements, 39.134 to 101.783 mm, f/4.6

- lens: US5576891A/embodiment-5-lens-table-25
- source: US5576891A
- example: Embodiment 5 lens table 25, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.134 to 101.783
- f_number: 4.6
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.134 to 101.783 mm at f/4.6, with a half field of 28.3 to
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
| 1 | 39.134 | 4.6 | 28.3 | 15.89 | 6.9975 |
| 2 | 63.089 | not given | not given | 7.63 | 30.595683 |
| 3 | 101.783 | not given | 12 | 2.5 | 68.714391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.996 | 1.85 | 1.62004 / 36.3 | element 1 |
| 2 | 32.61 | 1.75 | air |  |
| 3 | -18.461 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 24.818 | 4.2 | 1.58913 / 61.25 | element 3 |
| 5 | -22.203 | 0.92 | air | asphere |
| 6 | 53.254 | 3.78 | 1.48749 / 70.44 | element 4 |
| 7 | -15.164 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -70.883 | 3.03 | 1.7859 / 43.93 | element 5 |
| 10 | -20.945 | 2.29 | air | asphere |
| 11 | -15.738 | 1.5 | 1.713 / 53.94 | element 6 |
| 12 | 756.482 | 3.76 | air |  |
| 13 | -18.13 | 1.8 | 1.48749 / 70.44 | element 7 |
| 14 | -50.979 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.54784 | 1.53201E-05 | 6.92263E-08 | 6.35961E-09 | -4.0299E-11 |
| 10 | 0.27493 | -5.23876E-06 | 1.82076E-08 | -8.14736E-10 | 3.28204E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.134 | mm | 0.157 | printed | lens table of Embodiment 5 lens table 25 in text.md |
| f_2 | focal length | position 2 | 63.089 | mm | 0.252 | printed | lens table of Embodiment 5 lens table 25 in text.md |
| f_3 | focal length | position 3 | 101.783 | mm | 0.407 | printed | lens table of Embodiment 5 lens table 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
