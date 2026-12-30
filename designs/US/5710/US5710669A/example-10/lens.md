# Zoom lens, 15 elements, 17.5 to 34.08 mm, f/2.9

- lens: US5710669A/example-10
- source: US5710669A
- example: Example 10, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 34.08
- f_number: 2.9
- half_field_deg: 51.05 to 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle zoom lens". It has 15 elements
and 2 aspheric surfaces. The focal length is 17.5 to 34.08 mm at f/2.9, with a half field of 51.05
to 32.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d27 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 2.9 | 51.05 | 18.82 | 0.84 | 7.63 | 0 | 40.060328 |
| 2 | 27.45 | 2.9 | not given | 5.15 | 5.69 | 2.77 | 10.51 | 40.071945 |
| 3 | 34.08 | 2.9 | 32.4 | 1.1 | 8.46 | 0 | 17.66 | 40.096815 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.95 | 2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 18.64 | 15.13 | air |  |
| 3 | -58.99 | 1.2 | 1.83481 / 42.7 | element 2 |
| 4 | 84.59 | 2 | air |  |
| 5 | 109.08 | 3.1 | 1.80518 / 25.4 | element 3 |
| 6 | -155.22 | d6 | air |  |
| 7 | 101.19 | 1 | 1.85026 / 32.3 | element 4 |
| 8 | 26.6 | 4.55 | 1.48749 / 70.2 | element 5 |
| 9 | -80.2 | 0.15 | air |  |
| 10 | 35.15 | 4.35 | 1.744 / 44.8 | element 6 |
| 11 | -80.26 | d11 | air |  |
| 12 | infinity | 2.31 | air | stop |
| 13 | -89.55 | 1.2 | 1.883 / 40.8 | element 7 |
| 14 | 141.71 | 2.07 | air |  |
| 15 | -35.02 | 1.09 | 1.6968 / 55.5 | element 8 |
| 16 | 30.49 | 4 | 1.84666 / 23.9 | element 9 |
| 17 | -157.74 | 1.5 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 29.15 | 4.69 | 1.48749 / 70.2 | element 10 |
| 20 | 361.38 | 4.75 | 1.72916 / 54.7 | element 11 |
| 21 | -29.41 | 1.2 | 1.84666 / 23.8 | element 12 |
| 22 | -86.75 | 0.2 | air |  |
| 23 | 43.48 | 1.3 | 1.84666 / 23.8 | element 13 |
| 24 | 25.52 | 1.38 | air |  |
| 25 | 37.67 | 6.92 | 1.497 / 81.6 | element 14 |
| 26 | -37.4 | 1.6 | 1.81474 / 37 | element 15 |
| 27 | -51.716 | d27 | air | asphere |
| 28 | infinity | d28 | air | flare stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.292E-06 | -2.909E-09 | 6.879E-12 | -4.299E-15 | 8.092E-18 | 0 |
| 27 | 0 | 1.019E-05 | 1.828E-08 | -1.763E-10 | 2.251E-12 | -1.051E-14 | 1.909E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 27.45 | mm | 0.11 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 34.08 | mm | 0.136 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 28 is a flare stop behind the lens. Its distance from the last lens changes with the
  zoom. The distance from there to the image is not printed and is calculated.
