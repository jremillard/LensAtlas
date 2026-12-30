# Zoom lens, 14 elements, 5.15 to 122.4 mm, f/2.86 to 5.76

- lens: US8228614B2/example-3
- source: US8228614B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 122.4
- f_number: 2.86 to 5.76
- half_field_deg: 37 to 1.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 14 elements and 2 aspheric surfaces. The focal length is 5.15 to 122.4 mm at
f/2.86 to 5.76, with a half field of 37 to 1.82 degrees. The table gives 3 positions.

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
| 1 | 5.15 | 2.86 | 37 | 0.85 | 38.2 | 8.82 | 8.77 |
| 2 | 64.26 | 4.85 | 3.46 | 44.18 | 3.47 | 16.55 | 20.99 |
| 3 | 122.4 | 5.76 | 1.82 | 49.91 | 1.2 | 34.39 | 11.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.667 | 1.85 | 1.89676 / 23 | element 1 |
| 2 | 41.996 | 0.8 | 1.69591 / 17.7 | element 2 |
| 3 | 48.425 | 5.6 | 1.48749 / 70.2 | element 3 |
| 4 | -3887.949 | 0.1 | air |  |
| 5 | 43.929 | 4.6 | 1.6968 / 55.5 | element 4 |
| 6 | 162.379 | d6 | air |  |
| 7 | 45.933 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 9.395 | 3.36 | air |  |
| 9 | 75.336 | 1.05 | 1.883 / 40.8 | element 6 |
| 10 | 15 | 3.23 | air |  |
| 11 | -28.519 | 0.8 | 1.7725 / 49.6 | element 7 |
| 12 | -99.236 | 0.1 | air |  |
| 13 | 24.349 | 2.3 | 1.94595 / 18 | element 8 |
| 14 | 317.987 | d14 | air |  |
| 15 | infinity | 0.55 | air | stop |
| 16 | 9.395 | 3.14 | 1.8061 / 40.9 | element 9, asphere |
| 17 | 17.087 | 0.5 | air |  |
| 18 | 10.979 | 1.05 | 1.84666 / 23.9 | element 10 |
| 19 | 8.282 | 0.8 | air |  |
| 20 | 15.851 | 0.5 | 2.0033 / 28.3 | element 11 |
| 21 | 6.746 | 2.71 | 1.65844 / 50.9 | element 12 |
| 22 | -61.246 | d22 | air |  |
| 23 | 26.781 | 2.73 | 1.6779 / 55.3 | element 13, asphere |
| 24 | -20.359 | 0.6 | 1.69895 / 30.1 | element 14 |
| 25 | 5032.491 | d25 | air |  |
| 26 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 16 | -1.09031 | 1.08342E-04 | 6.99887E-07 | 1.86703E-10 |
| 23 | -21.0152 | 1.23185E-04 | -8.02678E-07 | 5.82125E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 64.26 | mm | 0.257 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 122.4 | mm | 0.49 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
