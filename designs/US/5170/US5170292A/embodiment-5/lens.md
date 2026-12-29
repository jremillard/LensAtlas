# Zoom lens, 13 elements, 28.5 to 82 mm, f/4.6 to 6.2

- lens: US5170292A/embodiment-5
- source: US5170292A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 82
- f_number: 4.6 to 6.2
- half_field_deg: 36 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 13
elements and 2 aspheric surfaces. The focal length is 28.5 to 82 mm at f/4.6 to 6.2, with a half
field of 36 to 14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 28.5 | 4.6 | 36 | 2.52 | 4.77 | 14.6 | 8.803994 |
| 2 | 48.3 | not given | not given | 10 | 3.82 | 6.44 | 29.523536 |
| 3 | 82 | 6.2 | 14 | 19.54 | 0.99 | 0.5 | 62.780198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.514 | 1.6 | 1.834 / 37.16 | element 1 |
| 2 | 27.093 | 10.569 | air | asphere |
| 3 | 555.84 | 4.124 | 1.72 / 46.03 | element 2 |
| 4 | -970.818 | 0.2 | air |  |
| 5 | 38.56 | 7.75 | 1.603 / 65.48 | element 3 |
| 6 | -61.507 | d6 | air |  |
| 7 | -39.329 | 1.45 | 1.81554 / 44.36 | element 4 |
| 8 | 19.5737 | 0.85 | air |  |
| 9 | 26.4526 | 4.25 | 1.80518 / 25.43 | element 5 |
| 10 | -78.486 | 5.625 | air |  |
| 11 | 54.39 | 2.15 | 1.6968 / 56.49 | element 6 |
| 12 | -572.95 | 1.1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -206.5 | 1.25 | 1.834 / 37.16 | element 7 |
| 15 | 24.083 | 0.2 | air |  |
| 16 | 26.672 | 4.85 | 1.51728 / 69.56 | element 8 |
| 17 | -18.615 | 0.2 | air |  |
| 18 | 573.927 | 3.25 | 1.734 / 51.49 | element 9 |
| 19 | -34.048 | 1.383 | air |  |
| 20 | -18.21 | 1.25 | 1.7847 / 26.22 | element 10 |
| 21 | -60.842 | 0.354 | air |  |
| 22 | -122.199 | 4 | 1.617 / 62.79 | element 11 |
| 23 | -19.7385 | d23 | air |  |
| 24 | -30.183 | 3.55 | 1.84666 / 23.78 | element 12 |
| 25 | -19.8169 | 2.45 | air |  |
| 26 | -17.16 | 1.55 | 1.726 / 53.56 | element 13, asphere |
| 27 | 84.486 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 9.8562E-07 | -6.5878E-09 | 2.7811E-11 | -4.6423E-14 |
| 26 | 0 | 1.0918E-05 | -4.2825E-08 | 3.7441E-10 | -5.8331E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.5 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 47.4963). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
