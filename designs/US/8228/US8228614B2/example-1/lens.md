# Zoom lens, 14 elements, 5.15 to 122.4 mm, f/2.86 to 5.76

- lens: US8228614B2/example-1
- source: US8228614B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 122.4
- f_number: 2.86 to 5.76
- half_field_deg: 36.99 to 1.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 14 elements and 2 aspheric surfaces. The focal length is 5.15 to 122.4 mm at
f/2.86 to 5.76, with a half field of 36.99 to 1.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.86 | 36.99 | 0.98 | 39.76 | 8.04 | 8.4 |
| 2 | 64.36 | 4.49 | 3.45 | 44.53 | 3.31 | 17.93 | 17.82 |
| 3 | 122.4 | 5.76 | 1.82 | 49.59 | 1.2 | 37.16 | 6.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.4 | 1.85 | 1.842 / 25.9 | element 1 |
| 2 | 42.611 | 0.64 | 1.63555 / 22.7 | element 2 |
| 3 | 48.51 | 5 | 1.497 / 81.5 | element 3 |
| 4 | 2752.829 | 0.1 | air |  |
| 5 | 44.458 | 4 | 1.6968 / 55.5 | element 4 |
| 6 | 152.332 | d6 | air |  |
| 7 | 46.077 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 9.519 | 3.32 | air |  |
| 9 | 40.035 | 1.05 | 1.883 / 40.8 | element 6 |
| 10 | 16.387 | 3.26 | air |  |
| 11 | -28.04 | 0.8 | 1.7725 / 49.6 | element 7 |
| 12 | 6103.356 | 0.1 | air |  |
| 13 | 24.399 | 2.3 | 1.92286 / 18.9 | element 8 |
| 14 | 1114.216 | d14 | air |  |
| 15 | infinity | 0.55 | air | stop |
| 16 | 9.29 | 3.14 | 1.8061 / 40.9 | element 9, asphere |
| 17 | 16.625 | 0.71 | air |  |
| 18 | 11.055 | 1.05 | 1.84666 / 23.9 | element 10 |
| 19 | 8.556 | 0.59 | air |  |
| 20 | 16.393 | 0.5 | 2.0033 / 28.3 | element 11 |
| 21 | 6.482 | 2.71 | 1.65844 / 50.9 | element 12 |
| 22 | -49.021 | d22 | air |  |
| 23 | 26.889 | 2.73 | 1.6779 / 55.3 | element 13, asphere |
| 24 | -28.503 | 0.6 | 1.69895 / 30.1 | element 14 |
| 25 | -15317.304 | d25 | air |  |
| 26 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 16 | -0.596143 | 3.39451E-05 | 4.33416E-07 | -7.03921E-12 |
| 23 | 10.6032 | -7.45081E-05 | 4.32244E-07 | 8.44883E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 64.36 | mm | 0.257 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 122.4 | mm | 0.49 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
