# Zoom lens, 13 elements, 18.5 to 53.6 mm, f/3.7 to 6

- lens: US10437026B2/example-4
- source: US10437026B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.6
- f_number: 3.7 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for zooming the zoom lens system". It has 13 elements and one aspheric surface. The focal length is
18.5 to 53.6 mm at f/3.7 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.7 | not given | 29.72 | 1 | 11.32 | 45.174344 |
| 2 | 35.7 | 4.7 | not given | 8.84 | 9.3 | 5.31 | 56.501514 |
| 3 | 53.6 | 6 | not given | 2.02 | 13.87 | 1.5 | 71.375565 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.25 | 1.9 | 1.5168 / 64.12 | element 1 |
| 2 | 16.6 | 0.15 | 1.5539 / 38.09 | element 2 |
| 3 | 13.845 | 10.7 | air | asphere |
| 4 | -170.312 | 1.4 | 1.5168 / 64.12 | element 3 |
| 5 | 55.92 | 0.1 | air |  |
| 6 | 33.079 | 2.8 | 1.8467 / 23.78 | element 4 |
| 7 | 56.888 | d7 | air |  |
| 8 | 42.316 | 1 | 1.6889 / 31.06 | element 5 |
| 9 | 17.208 | 4 | 1.5168 / 64.12 | element 6 |
| 10 | -119.089 | 0.1 | air |  |
| 11 | 22.273 | 2.5 | 1.4875 / 70.45 | element 7 |
| 12 | -369.961 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | -37.195 | 2.1 | 1.8052 / 25.43 | element 8 |
| 15 | -14.987 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 51.526 | 2 | air |  |
| 17 | 59.269 | 1.5 | 1.5168 / 64.12 | element 10 |
| 18 | 83.855 | d18 | air |  |
| 19 | -82.278 | 2.2 | 1.7725 / 49.61 | element 11 |
| 20 | -23.946 | 0.1 | air |  |
| 21 | 55.755 | 4.3 | 1.5182 / 58.89 | element 12 |
| 22 | -19.219 | 1 | 1.8052 / 25.43 | element 13 |
| 23 | -68.528 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.242E-05 | 1.02E-08 | 1.0764E-10 | 6.2354E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.47 | mm | 0.158 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35.7 | mm | 0.143 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.26 | mm | 0.213 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 53.6 | mm | 0.214 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.33 | mm | 0.173 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3: the patent prints κ = 0 in a formula with the root of 1 - κ h²/r², where a sphere has κ
  = 1. That is a parabola, K = -1. This file had K = 0 before. With K = -1 the blur on the axis is
  about 18 times smaller, and over the field about 13 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 45.1743),
  `bf_2` (calculated 56.5015), `bf_3` (calculated 71.3756). The patent means something else, or the
  number was misread.
- Conic of surface 3: the table prints 1 for the conical coefficient, which would be a sphere (K =
  0) in the equation of the patent. With it the lens is far from sharp at the long focal lengths.
  With K = -1 all positions are sharp. Example 11, whose surface 3 is alike, prints 0, which is K =
  -1.
