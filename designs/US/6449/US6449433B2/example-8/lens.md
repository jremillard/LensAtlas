# Zoom lens, 15 elements, 7.5 to 71.5 mm, f/2.17 to 3.6

- lens: US6449433B2/example-8
- source: US6449433B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 71.5
- f_number: 2.17 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 15 elements and 3
aspheric surfaces. The focal length is 7.5 to 71.5 mm at f/2.17 to 3.6. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.17 | not given | 1 | 35.75 | 1 | 1 | 2.031118 |
| 2 | 45 | 2.89 | not given | 45.3 | 5.453 | 3.838 | 5.947 | 2.052902 |
| 3 | 71.5 | 3.6 | not given | 49.091 | 4 | 2.749 | 14.698 | -1.698108 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.664 | 1.2 | 1.75518 / 129.92 | element 1 |
| 2 | 47.591 | 5.244 | 1.4931 / 83.58 | element 2 |
| 3 | 217.318 | 0.1 | air |  |
| 4 | 51.066 | 4.398 | 1.4931 / 83.58 | element 3 |
| 5 | 185.539 | d5 | air |  |
| 6 | 45.239 | 0.8 | 1.7545 / 51.57 | element 4 |
| 7 | 10.516 | 7.57 | air |  |
| 8 | -40.143 | 0.8 | 1.80223 / 44.75 | element 5 |
| 9 | 23.63 | 5.046 | 1.79123 / 22.82 | element 6 |
| 10 | -18.887 | 0.656 | air |  |
| 11 | -15.69 | 0.8 | 1.84666 / 23.82 | element 7 |
| 12 | -43.1 | d12 | air | asphere |
| 13 | infinity | 0.8 | air | stop |
| 14 | 13.866 | 2.194 | 1.78923 / 46.34 | element 8 |
| 15 | 74.387 | 5.348 | air |  |
| 16 | 13.726 | 3.113 | 1.73284 / 52.33 | element 9 |
| 17 | -13.373 | 0.8 | 1.84758 / 26.81 | element 10 |
| 18 | 8.964 | 0.1 | air |  |
| 19 | 7.206 | 1.439 | 1.5251 / 56.38 | element 11 |
| 20 | 14.351 | 2.601 | air | asphere |
| 21 | 21.969 | 1.379 | 1.7985 / 22.6 | element 12 |
| 22 | -1723.989 | d22 | air |  |
| 23 | 342.635 | 0.8 | 1.66384 / 35.98 | element 13 |
| 24 | 8.966 | 3 | air |  |
| 25 | 24.255 | 1.566 | 1.7985 / 22.6 | element 14 |
| 26 | 120.635 | d26 | air | asphere |
| 27 | 25.459 | 1.667 | 1.7985 / 22.6 | element 15 |
| 28 | 884.189 | 1.019 | air |  |
| 29 | infinity | 3 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.888E-05 | -3.9221E-08 | -5.8769E-10 |
| 20 | 0 | 4.418E-04 | 3.5794E-06 | 9.3325E-08 |
| 26 | 0 | -7.3523E-05 | -6.0792E-07 | -5.955E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 71.5 | mm | 0.286 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 65.6265). The
  patent means something else, or the number was misread.
