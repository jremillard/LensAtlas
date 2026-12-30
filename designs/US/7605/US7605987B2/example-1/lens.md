# Zoom lens, 9 elements, 6.62 to 45.6 mm, f/3.43 to 4.98

- lens: US7605987B2/example-1
- source: US7605987B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 45.6
- f_number: 3.43 to 4.98
- half_field_deg: 33.225 to 4.915
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and imaging apparatus
incorporating the same". It has 9 elements and 5 aspheric surfaces. The focal length is 6.62 to 45.6
mm at f/3.43 to 4.98. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.43 | 33.225 | 0.52 | 15.36 | 4.25 | 5.35 |
| 2 | 17.15 | 4.32 | 12.9 | 6.18 | 7.81 | 9.14 | 6.32 |
| 3 | 45.6 | 4.98 | 4.915 | 11.09 | 0.76 | 14.03 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 26.814 | 0.15 | air |  |
| 3 | 16.614 | 3.55 | 1.6935 / 53.2 | element 2 |
| 4 | -38.271 | d4 | air | asphere |
| 5 | -18.68 | 0.9 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 31.457 | 1.52 | air |  |
| 7 | -11.781 | 0.65 | 1.883 / 40.76 | element 4 |
| 8 | 11.281 | 0.3 | air |  |
| 9 | 15.787 | 1.93 | 1.94595 / 17.98 | element 5 |
| 10 | -47.915 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.36 | 2.57 | 1.51633 / 64.14 | element 6, asphere |
| 13 | -19.946 | 0.15 | air | asphere |
| 14 | 5.69 | 1.08 | 1.48749 / 70.44 | element 7 |
| 15 | 6.517 | 0.45 | 2.00069 / 25.46 | element 8 |
| 16 | 3.303 | d16 | air |  |
| 17 | 20.215 | 2.83 | 1.58313 / 59.46 | element 9, asphere |
| 18 | -21.822 | d18 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.75351E-05 | -1.00754E-07 | 3.89832E-10 | -1.49785E-12 | -1.61015E-10 |
| 5 | 0 | 4.13548E-04 | -3.58791E-06 | 7.64333E-08 | -4.12916E-10 | -1.61015E-10 |
| 12 | 0 | -1.01928E-03 | -1.59341E-05 | -2.39747E-06 | 2.31909E-07 | -1.61015E-10 |
| 13 | 0 | 7.79518E-04 | 2.444E-05 | -3.75874E-06 | 6.63439E-07 | -1.61015E-10 |
| 17 | 0 | 1.9652E-04 | 9.10322E-06 | -4.54522E-07 | 1.25377E-08 | -1.61015E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 17.15 | mm | 0.0686 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 45.6 | mm | 0.182 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
