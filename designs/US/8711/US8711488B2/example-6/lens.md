# Zoom lens, 7 elements, 3.968 to 11.11 mm, f/3.02 to 5.32

- lens: US8711488B2/example-6
- source: US8711488B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.968 to 11.11
- f_number: 3.02 to 5.32
- half_field_deg: 29.55 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 7 elements and 9 aspheric
surfaces. The focal length is 3.968 to 11.11 mm at f/3.02 to 5.32, with a half field of 29.55 to
11.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.968 | 3.018 | 29.55 | 1.1 | 7.2 | 1.5 |
| 2 | 7.36 | 4.206 | 17 | 2.747 | 2.411 | 4.643 |
| 3 | 11.11 | 5.322 | 11.45 | 1.155 | 1.052 | 7.594 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.415 | 0.7 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 5.9 | 1.85 | air | asphere |
| 3 | infinity | 5.7 | 1.84666 / 23.8 |  |
| 4 | infinity | d4 | air |  |
| 5 | 68.51 | 1 | 1.585 / 29 | element 2, asphere |
| 6 | -23.782 | 0.3 | air | asphere |
| 7 | -6.822 | 0.5 | 1.618 / 63.4 | element 3 |
| 8 | 40.248 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 3.866 | 1.1 | 1.5247 / 56.2 | element 4, asphere |
| 11 | -17.947 | 0.2 | air | asphere |
| 12 | 4.577 | 1.2 | 1.744 / 44.9 | element 5 |
| 13 | 50.024 | 0.55 | 1.80486 / 24.7 | element 6 |
| 14 | 3.568 | d14 | air | asphere |
| 15 | -9.402 | 0.9 | 1.5247 / 56.2 | element 7, asphere |
| 16 | -8.246 | 0.32 | air | asphere |
| 17 | infinity | 0.64 | 1.51633 / 64.1 |  |
| 18 | infinity | 3.8802 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.385885 | 4.092968E-05 | 1.432691E-05 | 0 | 0 |
| 2 | 0.3187257 | -1.432532E-04 | 2.742424E-05 | 0 | 0 |
| 5 | -745.2501 | 1.374952E-04 | -1.63913E-05 | -7.964808E-06 | 4.193447E-07 |
| 6 | 36.10333 | -4.387079E-04 | 9.202254E-05 | 0 | 0 |
| 10 | -0.5980257 | 6.699893E-04 | 3.535932E-05 | 0 | 0 |
| 11 | 14.27255 | -4.948741E-04 | -1.816462E-05 | 2.092921E-05 | 9.623156E-06 |
| 14 | 1.555918 | 3.638314E-03 | 7.979062E-04 | -9.953868E-05 | -2.406644E-04 |
| 15 | 11.45594 | 9.439475E-04 | 1.779935E-03 | 0 | 0 |
| 16 | -35.48695 | -6.780052E-03 | 1.898977E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.968 | mm | 0.0159 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.622 | mm | 0.0185 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.0294 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.622 | mm | 0.0185 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 11.11 | mm | 0.0444 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.622 | mm | 0.0185 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
