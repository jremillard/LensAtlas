# Zoom lens, 10 elements, 18.2 to 43.61 mm, f/3.15 to 5.76

- lens: US8547644B2/example-3
- source: US8547644B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 43.61
- f_number: 3.15 to 5.76
- half_field_deg: 34.62 to 17.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with
zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 18.2 to 43.61 mm at
f/3.15 to 5.76, with a half field of 34.62 to 17.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.15 | 34.62 | 13.81 | 2.18 | 5.43 | 3.39 |
| 2 | 31.21 | 4.44 | 23.64 | 4.32 | 2.16 | 6.18 | 10.16 |
| 3 | 43.61 | 5.76 | 17.39 | 1.21 | 2.13 | 5.92 | 17.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.055 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 14.434 | 4.34 | air |  |
| 3 | 22.517 | 2.46 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 37.699 | d4 | air |  |
| 5 | 19.542 | 3.63 | 1.59201 / 67 | element 3, asphere |
| 6 | -36.742 | 0.1 | air |  |
| 7 | 23.476 | 1.93 | 1.55332 / 71.7 | element 4 |
| 8 | -69.168 | 0.8 | 1.84666 / 23.9 | element 5 |
| 9 | 108.759 | d9 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -30.284 | 1.4 | 1.73077 / 40.5 | element 6, asphere |
| 12 | 14.52 | 0 | air |  |
| 13 | 14.622 | 3.03 | 1.55332 / 71.7 | element 7 |
| 14 | -12.579 | d14 | air |  |
| 15 | -28.953 | 2.36 | 1.80486 / 24.7 | element 8 |
| 16 | -15.406 | 3.46 | air | asphere |
| 17 | -9.066 | 1.2 | 1.804 / 46.6 | element 9 |
| 18 | -96.285 | d18 | air |  |
| 19 | -70 | 3.2 | 1.883 / 40.8 | element 10 |
| 20 | -30 | 0.1 | air |  |
| 21 | infinity | 2.36 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.1 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.50813E-06 | -3.45539E-09 | 2.01386E-10 | 3.32928E-13 |
| 5 | 0 | -3.93427E-05 | 1.54149E-07 | -2.9591E-09 | -5.34047E-13 |
| 11 | 0 | -8.13275E-05 | -1.47658E-07 | -1.23034E-08 | 3.30991E-10 |
| 16 | 0 | -2.82144E-05 | -5.96018E-07 | 1.03961E-08 | -1.86056E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.48 | mm | 0.0091 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 31.21 | mm | 0.125 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 43.61 | mm | 0.174 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
