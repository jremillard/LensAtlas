# Zoom projection lens, 10 elements, 28.9 to 82 mm, f/4.13 to 5.88

- lens: US6710931B1/example-7
- source: US6710931B1
- example: Example 7, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 82
- f_number: 4.13 to 5.88
- half_field_deg: 36.8 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and image pickup
apparatus and image projection apparatus using the same". It has 10 elements and one aspheric
surface. The focal length is 28.9 to 82 mm at f/4.13 to 5.88, with a half field of 36.8 to 14.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 4.13 | 36.8 | 35.36 | 1.86 | 12.77 | 38.928471 |
| 2 | 49.5 | not given | not given | 12.77 | 7.37 | 7.27 | 51.545452 |
| 3 | 82 | 5.88 | 14.8 | 1.1 | 12.74 | 1.9 | 72.605632 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.569 | 1.8 | 1.666718 / 48.3 | element 1 |
| 2 | 19.439 | 8.76 | air |  |
| 3 | -83.196 | 1.6 | 1.622992 / 58.2 | element 2 |
| 4 | 53.624 | 0.15 | air |  |
| 5 | 31.347 | 2.81 | 1.84666 / 23.8 | element 3 |
| 6 | 59.986 | d6 | air |  |
| 7 | 37.347 | 1 | 1.84666 / 23.8 | element 4 |
| 8 | 20.84 | 3.82 | 1.603112 / 60.6 | element 5 |
| 9 | -109.25 | 0.1 | air |  |
| 10 | 33.997 | 2.42 | 1.622992 / 58.2 | element 6 |
| 11 | -289.876 | d11 | air |  |
| 12 | infinity | 1.71 | air | stop |
| 13 | -89.465 | 0.8 | 1.666718 / 48.3 | element 7 |
| 14 | 11.81 | 2.95 | 1.762001 / 40.1 | element 8 |
| 15 | 54.376 | d15 | air |  |
| 16 | -81.002 | 1 | 1.58306 / 30.2 | element 9 |
| 17 | 148.189 | 0.72 | air | asphere |
| 18 | -129.191 | 2.18 | 1.51633 / 64.1 | element 10 |
| 19 | -25.978 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 2.7875E-05 | 1.33153E-07 | -1.58437E-09 | 9.93954E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 81.4399). The
  patent means something else, or the number was misread.
