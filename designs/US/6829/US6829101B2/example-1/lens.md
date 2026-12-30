# Zoom lens, 11 elements, 6.38777 to 62.7011 mm, f/2.8 to 3.716

- lens: US6829101B2/example-1
- source: US6829101B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.38777 to 62.7011
- f_number: 2.8 to 3.716
- half_field_deg: 30.4 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.38777 to 62.7011 mm at f/2.8 to 3.716,
with a half field of 30.4 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.38777 | 2.8 | 30.4 | 0.85 | 23.55354 | 5.0765 | 4.17463 | 4.87409 |
| 2 | 19.92911 | 3.5682 | 10.3 | 12.94104 | 11.46231 | 0.96535 | 5.42065 | 7.73933 |
| 3 | 62.7011 | 3.716 | 3.3 | 22.20362 | 2.2 | 0.8 | 10.91449 | 2.41065 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.9186 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 29.2256 | 6.7 | 1.48749 / 70.23 | element 2 |
| 3 | -256.3779 | 0.1 | air |  |
| 4 | 25.1547 | 4.1 | 1.618 / 63.33 | element 3 |
| 5 | 74.2475 | d5 | air |  |
| 6 | 87.3958 | 1.1 | 1.883 / 40.76 | element 4 |
| 7 | 8.2457 | 4.3 | air |  |
| 8 | -22.1978 | 0.85 | 1.51633 / 64.14 | element 5 |
| 9 | 10.9872 | 3.2 | 1.84666 / 23.78 | element 6 |
| 10 | 67.0434 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.8629 | 2.5 | 1.6935 / 53.21 | element 7, asphere |
| 13 | -9.8254 | 0.7 | 1.801 / 34.97 | element 8 |
| 14 | -31.7314 | 0.15 | air |  |
| 15 | 7.8387 | 2.3 | 1.497 / 81.54 | element 9 |
| 16 | -57.4149 | 1 | 1.834 / 37.16 | element 10 |
| 17 | 5.1149 | d17 | air |  |
| 18 | 13.5959 | 2.7 | 1.58913 / 61.15 | element 11, asphere |
| 19 | -29.987 | d19 | air | asphere |
| 20 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.2006 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.958 | 7.5172E-05 | 2.9092E-07 | -4.4597E-09 | 0 |
| 18 | -0.0061 | -1.7402E-04 | -1.4408E-05 | 5.6345E-07 | -4.2084E-09 |
| 19 | 29.8544 | -5.5146E-05 | -1.2498E-05 | 2.8008E-07 | 1.3134E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.38777 | mm | 0.0256 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 19.92911 | mm | 0.0797 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 62.7011 | mm | 0.251 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
