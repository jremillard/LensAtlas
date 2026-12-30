# Zoom lens, 15 elements, 28.8 to 291 mm, f/3.7 to 5.8

- lens: US6556356B2/example-6
- source: US6556356B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 291
- f_number: 3.7 to 5.8
- half_field_deg: 38.05 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and 2
aspheric surfaces. The focal length is 28.8 to 291 mm at f/3.7 to 5.8, with a half field of 38.05 to
4.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d23 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.7 | 38.05 | 1.9625 | 30.553 | 6.7231 | 37.997583 |
| 2 | 108.15 | 5.23 | 10.955 | 33.478 | 12.8108 | 1.9505 | 78.770474 |
| 3 | 291 | 5.8 | 4.135 | 57.0396 | 2.25 | 1 | 98.447987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.5168 / 64.2 |  |
| 2 | infinity | 3.87 | air |  |
| 3 | 80.9389 | 2.1 | 1.84666 / 23.78 | element 1 |
| 4 | 54.7509 | 8.8 | 1.603 / 65.47 | element 2 |
| 5 | -2508.6358 | 0.1 | air |  |
| 6 | 75.264 | 3 | 1.72916 / 54.66 | element 3 |
| 7 | 107.3062 | d7 | air |  |
| 8 | 78.8585 | 0.3 | 1.55281 / 37.63 | element 4, asphere |
| 9 | 76.8372 | 1.6 | 1.83481 / 42.72 | element 5 |
| 10 | 18.3941 | 7.05 | air |  |
| 11 | -37.7867 | 1 | 1.804 / 46.58 | element 6 |
| 12 | 142.4901 | 0.1 | air |  |
| 13 | 39.8973 | 4.95 | 1.84666 / 23.78 | element 7 |
| 14 | -44.5206 | 0.95 | air |  |
| 15 | -28.3776 | 1 | 1.755 / 52.32 | element 8 |
| 16 | 255.3427 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 29.4347 | 5.15 | 1.497 / 81.61 | element 9 |
| 19 | -93.7525 | 0.1 | air |  |
| 20 | 31.7222 | 4.1 | 1.58913 / 61.18 | element 10 |
| 21 | 431.0363 | 2.1 | air |  |
| 22 | -44.7999 | 1 | 1.7552 / 27.51 | element 11 |
| 23 | 100.8922 | d23 | air |  |
| 24 | 30.4775 | 5.75 | 1.58913 / 61.18 | element 12, asphere |
| 25 | -45.816 | 2.85 | air |  |
| 26 | 47.0047 | 1.1 | 1.804 / 46.58 | element 13 |
| 27 | 20.4486 | 3.2 | air |  |
| 28 | 55.9586 | 7.45 | 1.59551 / 39.23 | element 14 |
| 29 | -13.4318 | 1 | 1.83481 / 42.72 | element 15 |
| 30 | -122.851 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 10 | -4.5487E-07 | 2.1606E-10 | -3.9147E-11 | 1.5643E-13 |
| 24 | -7.838 | 2.0873E-05 | -9.373E-08 | 3.0772E-10 | -4.4141E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.195 | mm | 0.153 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 108.15 | mm | 0.433 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 79.1948 | mm | 0.317 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 291 | mm | 1.16 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 99.0122 | mm | 0.396 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 37.9976),
  `bf_2` (calculated 78.7705), `bf_3` (calculated 98.448). The patent means something else, or the
  number was misread.
