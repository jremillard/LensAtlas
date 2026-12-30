# Zoom lens, 11 elements, 12 to 72 mm, f/1.75 to 5

- lens: US11061203B2/example-9
- source: US11061203B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.75 to 5
- half_field_deg: 41.86 to 8.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 11 elements and 2 aspheric surfaces. The focal
length is 12 to 72 mm at f/1.75 to 5, with a half field of 41.86 to 8.49 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.75 | 41.86 | 45.38 | 1.52 | 5.56 | 14.25 |
| 2 | 22.77 | 3.2 | 25.27 | 23.48 | 4.99 | 21.88 | 16.36 |
| 3 | 72 | 5 | 8.49 | 1.58 | 30.79 | 32.86 | 1.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.372 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 20.741 | 12.27 | air |  |
| 3 | -30.19 | 1.5 | 1.59522 / 67.7 | element 2 |
| 4 | 74.369 | 2.42 | 1.92286 / 18.9 | element 3 |
| 5 | 1067.731 | d5 | air |  |
| 6 | infinity | 0.69 | air | stop |
| 7 | 25.875 | 6.21 | 1.58313 / 59.4 | element 4, asphere |
| 8 | -157.352 | 0.7 | air | asphere |
| 9 | 52.195 | 4.41 | 1.53775 / 74.7 | element 5 |
| 10 | -78.215 | 1.4 | air |  |
| 11 | 50.077 | 1.1 | 1.90366 / 31.3 | element 6 |
| 12 | 19.789 | 0.78 | air |  |
| 13 | 20.94 | 7.57 | 1.43875 / 94.7 | element 7 |
| 14 | -31.077 | d14 | air |  |
| 15 | -108.848 | 0.8 | 1.497 / 81.5 | element 8 |
| 16 | 16.182 | d16 | air |  |
| 17 | 208.488 | 4.23 | 1.83481 / 42.7 | element 9 |
| 18 | -70.25 | 2.23 | air |  |
| 19 | -40.013 | 1.2 | 1.78472 / 25.7 | element 10 |
| 20 | -659.355 | 0.49 | air |  |
| 21 | 51.723 | 5.32 | 1.497 / 81.5 | element 11 |
| 22 | -31.93 | d22 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 4.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -5.72822E-06 | -5.53282E-08 | 6.85585E-10 | -2.83359E-12 | 4.59793E-15 |
| 8 | 0 | 1.87082E-05 | -4.44276E-08 | 5.91147E-10 | -2.21901E-12 | 3.46366E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 19.39 | mm | 0.0776 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 22.77 | mm | 0.0911 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.5 | mm | 0.086 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.63 | mm | 0.036 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
