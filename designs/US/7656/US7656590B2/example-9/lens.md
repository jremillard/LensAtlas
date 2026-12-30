# Zoom lens, 6 elements, 8.12 to 23.39 mm, f/2.89 to 5.45

- lens: US7656590B2/example-9
- source: US7656590B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.12 to 23.39
- f_number: 2.89 to 5.45
- half_field_deg: 31.975 to 11.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 6
elements and 7 aspheric surfaces. The focal length is 8.12 to 23.39 mm at f/2.89 to 5.45, with a
half field of 31.975 to 11.01 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 8.12 | 2.89 | 31.975 | 14.93 | 1.1 | 2.5 | 4.28 |
| 2 | 10.4 | 3.3 | 24.62 | 11.15 | 3.88 | 2.2 | 3.7 |
| 3 | 13.48 | 3.84 | 18.9 | 7.91 | 5.84 | 3.1 | 3.31 |
| 4 | 18.03 | 4.6 | 14.18 | 4.98 | 7.43 | 5.23 | 3.14 |
| 5 | 23.39 | 5.45 | 11.01 | 2.73 | 9.23 | 7.41 | 3.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.706 | 0.7 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 18.885 | 0.78 | 1.63494 / 23.22 | element 2 |
| 3 | 49.972 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 5.032 | 1.71 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -30.235 | 0.3 | air | asphere |
| 7 | 10.531 | 1.49 | 1.8081 / 22.76 | element 4 |
| 8 | 3.487 | d8 | air |  |
| 9 | 80 | 0.8 | 1.52542 / 55.78 | element 5 |
| 10 | 26.257 | d10 | air | asphere |
| 11 | 61.805 | 2.4 | 1.52542 / 55.78 | element 6, asphere |
| 12 | -9.6 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -15.776 | -4.22513E-04 | 1.52534E-05 | -2.58294E-07 | 2.15094E-09 |
| 3 | 62.986 | -5.46325E-05 | 5.22355E-07 | 7.47251E-08 | -2.59679E-09 |
| 5 | -1.375 | 5.9276E-04 | 3.29704E-06 | -2.37832E-07 | 0 |
| 6 | 58.183 | 6.74242E-04 | 6.09294E-06 | 0 | 0 |
| 10 | 0 | -2.61727E-05 | 5.69324E-06 | -1.96963E-06 | 6.99317E-08 |
| 11 | 70.208 | 0 | 0 | 0 | 0 |
| 12 | -8.029 | -7.13654E-04 | 1.19084E-05 | 1.96023E-08 | -1.05869E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 10.4 | mm | 0.0416 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 13.48 | mm | 0.0539 | printed | lens table of Example 9 in text.md |
| f_4 | focal length | position 4 | 18.03 | mm | 0.0721 | printed | lens table of Example 9 in text.md |
| f_5 | focal length | position 5 | 23.39 | mm | 0.0936 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Example 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.975 deg, position 1 | 4.55 | mm | 0.091 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The paraxial image moves from 0.46 to 0.01 behind the last surface over the zoom range, in the
  other examples it stays in place. So one number of the table is probably misprinted. Several
  single changes would cure it, so nothing is changed.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 5.89039),
  `ih_1` (calculated 4.77911). The patent means something else, or the number was misread.
