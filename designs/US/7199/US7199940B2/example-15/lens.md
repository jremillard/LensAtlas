# Zoom lens, 16 elements, 7.31 to 86.4 mm, f/2.7 to 5.43

- lens: US7199940B2/example-15
- source: US7199940B2
- example: Example 15, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.31 to 86.4
- f_number: 2.7 to 5.43
- half_field_deg: 39.57 to 3.725
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 7.31 to 86.4 mm at f/2.7 to 5.43, with a half field of 39.57
to 3.725 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.31 | 2.7 | 39.57 | 2.8 | 26.5465 | 12.3712 | 5 | 0.989555 |
| 2 | 27.5 | 3.91 | 11.585 | 30.0853 | 9.4764 | 1.5905 | 24.4219 | 0.996238 |
| 3 | 86.4 | 5.43 | 3.725 | 48.9465 | 2.5 | 0.5 | 44.7056 | 1.004398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.856 | 1.7 | 1.84666 / 23.78 | element 1 |
| 2 | 53.7263 | 7.38 | 1.6516 / 58.55 | element 2 |
| 3 | 301.4766 | 0.1 | air |  |
| 4 | 55.7153 | 5.8 | 1.49782 / 82.52 | element 3 |
| 5 | 219.4287 | d5 | air |  |
| 6 | 54.9985 | 1.2 | 1.83481 / 42.71 | element 4 |
| 7 | 10.6469 | 5.5 | air |  |
| 8 | -33.4982 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 23.961 | 0.5 | air |  |
| 10 | 18.6438 | 4.4 | 1.84666 / 23.78 | element 6 |
| 11 | -27.6262 | 0.49 | air |  |
| 12 | -20.2678 | 0.8 | 1.8044 / 39.58 | element 7 |
| 13 | 142.9604 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 28.7946 | 1.96 | 1.8061 / 40.92 | element 8 |
| 16 | 16.3971 | 3.2 | 1.49782 / 82.52 | element 9 |
| 17 | -39.8655 | 1 | air |  |
| 18 | 22.7205 | 3.2 | 1.48749 / 70.23 | element 10 |
| 19 | -15.2325 | 1.05 | 1.56384 / 60.66 | element 11 |
| 20 | 50 | d20 | air |  |
| 21 | 27.1863 | 4.2 | 1.58913 / 61.25 | element 12 |
| 22 | -38.3195 | 0.1 | air | asphere |
| 23 | 16.2745 | 2.74 | 1.6393 / 44.87 | element 13 |
| 24 | 49.991 | 1.13 | 1.79504 / 28.54 | element 14 |
| 25 | 11.8165 | d25 | air |  |
| 26 | 21.1657 | 3.5 | 1.755 / 52.32 | element 15 |
| 27 | -250 | 2.2 | 1.80518 / 25.42 | element 16 |
| 28 | 58.3737 | 5.0447 | air |  |
| 29 | infinity | 1.72 | 1.54437 / 70.51 |  |
| 30 | infinity | 0.96 | air |  |
| 31 | infinity | 0.5 | 1.5168 / 64.19 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 1.3115 | 2.8377E-05 | -8.3876E-08 | 2.1857E-09 | -1.9709E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.31 | mm | 0.0292 | printed | lens table of Example 15 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.999 | mm | 0.006 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 27.5 | mm | 0.11 | printed | lens table of Example 15 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.999 | mm | 0.0138 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 86.4 | mm | 0.346 | printed | lens table of Example 15 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.999 | mm | 0.0432 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.989555). The
  patent means something else, or the number was misread.
