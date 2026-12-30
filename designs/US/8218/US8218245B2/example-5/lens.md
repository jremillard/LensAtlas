# Zoom lens, 16 elements, 14.28 to 147 mm, f/3.65 to 5.86

- lens: US8218245B2/example-5
- source: US8218245B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.28 to 147
- f_number: 3.65 to 5.86
- half_field_deg: 38.95 to 4.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 to 147 mm at f/3.65 to 5.86, with a half field of 38.95 to 4.26
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.65 | 38.955 | 0.7 | 21.69 | 8.69 | 0.1 |
| 2 | 25.25 | 4.59 | 23.575 | 9.57 | 12.03 | 3.3 | 13.63 |
| 3 | 45.74 | 5.16 | 13.395 | 26.07 | 7.18 | 0.89 | 27.85 |
| 4 | 83.01 | 5.62 | 7.485 | 47.13 | 4.38 | 0.38 | 34.67 |
| 5 | 147 | 5.86 | 4.265 | 59.32 | 0.9 | 0.1 | 43.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.827 | 1.55 | 1.85026 / 32.35 | element 1 |
| 2 | 50.005 | 0.15 | air |  |
| 3 | 49.486 | 7.9 | 1.43875 / 94.93 | element 2 |
| 4 | 2503.136 | 0.15 | air |  |
| 5 | 63.417 | 4.2 | 1.497 / 81.54 | element 3 |
| 6 | 202.259 | d6 | air |  |
| 7 | 88.406 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 68.288 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 12.046 | 6.89 | air |  |
| 10 | -22.888 | 1.2 | 1.43875 / 94.93 | element 6 |
| 11 | 20.618 | 0.1 | air |  |
| 12 | 19.429 | 5 | 1.6398 / 34.46 | element 7 |
| 13 | -41.58 | 3.46 | air |  |
| 14 | -20.885 | 1.3 | 1.6968 / 55.53 | element 8 |
| 15 | 1358.863 | 1.45 | 1.75211 / 25.05 | element 9 |
| 16 | -67.178 | d16 | air |  |
| 17 | infinity | 1.52 | air | stop |
| 18 | 32.147 | 3.4 | 1.4965 / 81.53 | element 10 |
| 19 | -38.977 | 0.15 | air |  |
| 20 | 25.2 | 4.7 | 1.51742 / 52.43 | element 11 |
| 21 | -23.274 | 1 | 1.816 / 46.62 | element 12 |
| 22 | 37.095 | d22 | air |  |
| 23 | 16.864 | 3.6 | 1.4965 / 81.53 | element 13, asphere |
| 24 | 137.532 | 0.15 | air | asphere |
| 25 | 47.71 | 2.7 | 1.53172 / 48.84 | element 14 |
| 26 | -171.062 | 0.15 | air |  |
| 27 | -1597.028 | 1.1 | 1.883 / 40.76 | element 15 |
| 28 | 17.549 | 5.7 | 1.4965 / 81.53 | element 16 |
| 29 | -61.762 | d29 | air | asphere |
| 30 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 31 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -92.354 | 4.21545E-05 | -1.26291E-07 | 3.13014E-10 | -4.66794E-13 |
| 23 | 0.105 | -1.30987E-05 | -8.36294E-08 | -1.40926E-10 | 3.72496E-12 |
| 24 | -189.705 | -1.64354E-05 | -2.96768E-07 | 1.54547E-09 | 1.88779E-12 |
| 29 | -85.536 | 3.16927E-05 | 8.39061E-07 | -2.83567E-09 | 1.48768E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 34.13 | mm | 0.137 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.955 deg, position 1 | 11.15 | mm | 0.223 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 25.25 | mm | 0.101 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 47.67 | mm | 0.191 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 45.74 | mm | 0.183 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 61.88 | mm | 0.248 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 83.01 | mm | 0.332 | printed | lens table of Example 5 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 68.7 | mm | 0.275 | printed | lens table of Example 5 in text.md |
| f_5 | focal length | position 5 | 147 | mm | 0.588 | printed | lens table of Example 5 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 77.82 | mm | 0.311 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
