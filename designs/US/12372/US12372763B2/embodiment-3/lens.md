# Zoom lens, 21 elements, 7.8 to 170.11 mm, f/1.8 to 2.68

- lens: US12372763B2/embodiment-3
- source: US12372763B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 7.8 to 170.11
- f_number: 1.8 to 2.68
- half_field_deg: not given
- wavelength_um: 0.4861
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
21 elements and one aspheric surface. The focal length is 7.8 to 170.11 mm at f/1.8 to 2.68. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4861 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 24, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 7.8 | 1.8 | not given | 0.39 | 60.06 | 6.57 | 3.75 |
| 2 | 25.8 | not given | not given | 33.23 | 13.48 | 15.95 | 8.1 |
| 3 | 170.11 | 2.68 | not given | 55.49 | 11.78 | 1.42 | 2.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -190.007 | 2.3 | 1.72047 / 34.7 | element 1 |
| 2 | 156.768 | 4.87 | air |  |
| 3 | 694.892 | 2.2 | 1.84666 / 23.8 | element 2 |
| 4 | 275.524 | 8.7 | 1.43875 / 94.9 | element 3 |
| 5 | -179.515 | 0.4 | air |  |
| 6 | 166.357 | 10.9 | 1.43387 / 95.1 | element 4 |
| 7 | -137.515 | 7.02 | air |  |
| 8 | 130.075 | 7.65 | 1.5924 / 68.3 | element 5 |
| 9 | -477.969 | 0.15 | air |  |
| 10 | 62.052 | 6.2 | 1.72916 / 54.7 | element 6 |
| 11 | 125.67 | d11 | air |  |
| 12 | 65.339 | 1 | 1.883 / 40.8 | element 7 |
| 13 | 14.55 | 6.16 | air |  |
| 14 | -44.448 | 6.77 | 1.8081 / 22.8 | element 8 |
| 15 | -12.423 | 0.75 | 1.883 / 40.8 | element 9 |
| 16 | 88.606 | 0.18 | air |  |
| 17 | 30.523 | 2.44 | 1.6668 / 33 | element 10 |
| 18 | 92.262 | d18 | air |  |
| 19 | -37.712 | 0.75 | 1.757 / 47.8 | element 11 |
| 20 | 67.757 | 2.32 | 1.84649 / 23.9 | element 12 |
| 21 | -717.839 | d21 | air |  |
| 22 | 93.745 | 4.84 | 1.64 / 60.1 | element 13 |
| 23 | -45.035 | d23 | air | asphere |
| 24 | 24 | 2 | air |  |
| 25 | 56.188 | 6.38 | 1.51742 / 52.4 | element 14 |
| 26 | -36.997 | 1 | 1.834 / 37.2 | element 15 |
| 27 | -181.518 | 3 | air |  |
| 28 | infinity | 17.45 | 1.83481 / 42.7 |  |
| 29 | infinity | 17.27 | air |  |
| 30 | -50.475 | 3.08 | 1.59551 / 39.2 | element 16 |
| 31 | -31.933 | 0.14 | air |  |
| 32 | -153.829 | 0.8 | 1.801 / 35 | element 17 |
| 33 | 36.989 | 5.2 | 1.51823 / 58.9 | element 18 |
| 34 | -76.826 | 0.15 | air |  |
| 35 | 100.83 | 6.31 | 1.48749 / 70.2 | element 19 |
| 36 | -24.223 | 0.85 | 1.883 / 40.8 | element 20 |
| 37 | -69.487 | 0.22 | air |  |
| 38 | 55.839 | 4.17 | 1.51633 / 64.1 | element 21 |
| 39 | -68.775 | 4.5 | air |  |
| 40 | infinity | 33 | 1.60859 / 46.4 |  |
| 41 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 42 | infinity | 6.95 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 23 | -0.695534 | 1.29096E-06 | 3.74923E-10 | 5.46374E-12 | -1.71339E-14 | 9.53627E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 40.62 | mm | 0.162 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 25.8 | mm | 0.103 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 40.62 | mm | 0.162 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 170.11 | mm | 0.68 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 40.62 | mm | 0.162 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
