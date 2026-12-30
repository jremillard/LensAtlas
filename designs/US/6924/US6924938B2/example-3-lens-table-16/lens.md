# Zoom lens, 12 elements, 7.4 to 71.774 mm, f/3.2 to 4.4

- lens: US6924938B2/example-3-lens-table-16
- source: US6924938B2
- example: Example 3 lens table 16, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 71.774
- f_number: 3.2 to 4.4
- half_field_deg: 33.511 to 3.707
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 5 aspheric surfaces. The focal length is 7.4 to 71.774 mm at f/3.2
to 4.4, with a half field of 33.511 to 3.707 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.4 | 3.2 | 33.511 | 0.804 | 22.644 | 13.349 | 2.851 | 2.407 | 4.649391 |
| 2 | 23.9 | not given | not given | 14.741 | 8.687 | 7.688 | 6.276 | 2.998 | 6.31182 |
| 3 | 71.774 | 4.4 | 3.707 | 22.227 | 1.221 | 1 | 19.327 | 1.7 | 1.2405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.324 | 1.2 | 1.81 / 32.4 | element 1 |
| 2 | 28.72 | 4.34 | 1.62 / 60.3 | element 2 |
| 3 | 316.9 | 0.1 | air |  |
| 4 | 26.521 | 4.556 | 1.616 / 60.5 | element 3, asphere |
| 5 | -1623.049 | d5 | air |  |
| 6 | -233.391 | 1 | 1.843 / 28.4 | element 4, asphere |
| 7 | 11.103 | 3.185 | air |  |
| 8 | -64.989 | 0.8 | 1.587 / 62.1 | element 5 |
| 9 | 11.604 | 2.933 | 1.847 / 23.8 | element 6 |
| 10 | -33.164 | 0.8 | 1.835 / 43 | element 7 |
| 11 | 34.007 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 11.848 | 1.313 | 1.487 / 70.4 | element 8, asphere |
| 14 | 20.383 | d14 | air |  |
| 15 | 14.12268 | 2.488 | 1.506 / 68.4 | element 9, asphere |
| 16 | -24.665 | 0.1 | air |  |
| 17 | 13.579 | 3.222 | 1.693 / 54.1 | element 10 |
| 18 | -18.727 | 3.5 | 1.783 / 32.3 | element 11 |
| 19 | 7.417 | d19 | air |  |
| 20 | 13.963 | 1.565 | 1.487 / 70.4 | element 12, asphere |
| 21 | 110.201 | d21 | air |  |
| 22 | infinity | 0.927 | 1.549 / 69.3 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.147 | -1.17E-06 | -1.81E-09 | -1.63E-12 | -4E-15 |
| 6 | 329.27 | 2.54E-05 | -1.79E-07 | 2.11E-09 | -9.67E-12 |
| 13 | -2.312 | 1.03E-04 | -4.38E-07 | -8.49E-10 | -6.16E-14 |
| 15 | -0.886 | -4.16E-05 | 5.05E-08 | 2.28E-09 | -3.7E-11 |
| 20 | -0.37 | -2.44E-06 | -3.88E-07 | 7.45E-08 | -1.57E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 3 lens table 16 in text.md |
| f_2 | focal length | position 2 | 23.9 | mm | 0.0956 | printed | lens table of Example 3 lens table 16 in text.md |
| f_3 | focal length | position 3 | 71.774 | mm | 0.287 | printed | lens table of Example 3 lens table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The last air space d21 cannot be right as printed: with it the image moves by some millimetres
  against the filter while zooming. The sum of d14 or d13, d19, d21 and the distance to the image is
  the same at all positions, so only the split between d21 and the last distance is wrong. The focal
  lengths do not depend on it.
