# Zoom lens, 12 elements, 24 to 58 mm, f/4.18 to 5.65

- lens: US5170292A/embodiment-1
- source: US5170292A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 58
- f_number: 4.18 to 5.65
- half_field_deg: 41 to 20
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 12
elements and 2 aspheric surfaces. The focal length is 24 to 58 mm at f/4.18 to 5.65, with a half
field of 41 to 20 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 24 | 4.18 | 41 | 3.22 | 5.73 | 14.63 | 6.453915 |
| 2 | 37.8 | not given | not given | 10.7 | 5.07 | 5.82 | 25.43536 |
| 3 | 58 | 5.65 | 20 | 20.24 | 2.46 | 0.26 | 49.857886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.619 | 1.6 | 1.834 / 37.16 | element 1 |
| 2 | 24.698 | 16.5 | air | asphere |
| 3 | 42.039 | 7.68 | 1.603 / 65.48 | element 2 |
| 4 | -58.489 | d4 | air |  |
| 5 | -44.3626 | 1.4 | 1.81554 / 44.36 | element 3 |
| 6 | 20.0947 | 0.85 | air |  |
| 7 | 26.467 | 3.85 | 1.80518 / 25.43 | element 4 |
| 8 | -78.313 | 6.167 | air |  |
| 9 | 32.2582 | 2.15 | 1.6968 / 55.52 | element 5 |
| 10 | 81.507 | 1.1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -289.406 | 1.25 | 1.834 / 37.16 | element 6 |
| 13 | 24.597 | 0.2 | air |  |
| 14 | 26.746 | 4.85 | 1.51728 / 69.56 | element 7 |
| 15 | -19.7882 | 0.2 | air |  |
| 16 | 173.823 | 3.25 | 1.734 / 51.49 | element 8 |
| 17 | -33.26 | 1.383 | air |  |
| 18 | -18.835 | 1.25 | 1.7847 / 26.22 | element 9 |
| 19 | -157.482 | 0.354 | air |  |
| 20 | 398.704 | 4 | 1.617 / 62.79 | element 10 |
| 21 | -21.808 | d21 | air |  |
| 22 | -32.9125 | 3.55 | 1.84666 / 23.78 | element 11 |
| 23 | -21.169 | 3 | air |  |
| 24 | -18.2255 | 1.55 | 1.726 / 53.56 | element 12, asphere |
| 25 | 91.062 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.5051E-08 | -6.8995E-09 | 1.8936E-11 | -4.2977E-14 |
| 24 | 0 | 6.9639E-06 | -2.803E-08 | 2.01E-10 | -7.7743E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 37.8 | mm | 0.151 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 58 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 38.0065). The
  printed spaces do not belong exactly to this focal length.
