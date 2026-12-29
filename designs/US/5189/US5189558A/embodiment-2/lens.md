# Zoom lens, 11 elements, 6.49 to 48.9 mm, f/1.4 to 2.2

- lens: US5189558A/embodiment-2
- source: US5189558A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 48.9
- f_number: 1.4 to 2.2
- half_field_deg: 25.9 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 11 elements and one aspheric surface. The focal length is 6.49 to 48.9 mm at f/1.4
to 2.2, with a half field of 25.9 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 1.4 | 25.9 | 1 | 14.619 | 6.351 | 2.58 | 0.009844 |
| 2 | 17.82 | not given | not given | 9.287 | 6.332 | 3.5 | 5.431 | 0.010126 |
| 3 | 48.9 | 2.2 | 3.7 | 14.619 | 1 | 6.931 | 2 | 0.01092 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.3585 | 1 | 1.80518 / 25.43 | element 1 |
| 2 | 23.737 | 5.6 | 1.60311 / 60.7 | element 2 |
| 3 | -71.5301 | 0.15 | air |  |
| 4 | 17.1706 | 3.8 | 1.60311 / 60.7 | element 3 |
| 5 | 43.6355 | d5 | air |  |
| 6 | 1140.8303 | 1.1026 | 1.6968 / 55.52 | element 4 |
| 7 | 6.8647 | 2 | air |  |
| 8 | -9.8125 | 1 | 1.6968 / 55.52 | element 5 |
| 9 | 8.1232 | 2.6 | 1.80518 / 25.43 | element 6 |
| 10 | 735.9093 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 13.4774 | 3.4 | 1.60311 / 60.7 | element 7 |
| 13 | -65.0959 | 0.3 | air |  |
| 14 | 16.4183 | 2.5 | 1.60311 / 60.7 | element 8 |
| 15 | 141.9059 | 0.3 | air |  |
| 16 | 8.68 | 2.4 | 1.60311 / 60.7 | element 9 |
| 17 | 17.8996 | 0.7 | air |  |
| 18 | -28.6777 | 1.2104 | 1.80518 / 25.43 | element 10 |
| 19 | 8.611 | d19 | air |  |
| 20 | 8.9305 | 3.3 | 1.56384 / 60.69 | element 11, asphere |
| 21 | -18.5051 | d21 | air |  |
| 22 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 23 | infinity | 1.21 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 20 | 0 | -3.7686E-04 | -1.6869E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 17.82 | mm | 0.0713 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48.9 | mm | 0.196 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
