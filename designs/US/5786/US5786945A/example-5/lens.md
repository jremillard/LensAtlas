# Zoom lens, 5 elements, 39.41 to 67.48 mm, f/6.43 to 11.01

- lens: US5786945A/example-5
- source: US5786945A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.41 to 67.48
- f_number: 6.43 to 11.01
- half_field_deg: 28.05 to 17.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 39.41 to 67.48 mm at f/6.43 to 11.01, with a half field of
28.05 to 17.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.41 | 6.43 | 28.05 | 10.338 | 9.063696 |
| 2 | 51.5 | 8.4 | 22.56 | 6.028 | 21.224206 |
| 3 | 67.48 | 11.01 | 17.74 | 2.7 | 37.300967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.8268 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 151.3777 | 0.2 | air | asphere |
| 3 | 32.3126 | 5.8362 | 1.49241 / 57.66 | element 2 |
| 4 | -29.3156 | 0.6 | air |  |
| 5 | -99.622 | 6.6201 | 1.48749 / 70.21 | element 3 |
| 6 | -15.4004 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -119.0289 | 2 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -182.8 | 7.4878 | air |  |
| 10 | -9.2019 | 3.1369 | 1.49241 / 57.66 | element 5 |
| 11 | -29.7695 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 8.747E-05 | 2.1386E-07 | 3.8566E-09 | 6.9078E-12 |
| 8 | 0 | 6.9406E-05 | 2.7756E-07 | 6.7331E-09 | -4.3529E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.41 | mm | 0.158 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.063 | mm | 0.0363 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 51.5 | mm | 0.206 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.224 | mm | 0.0849 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 67.48 | mm | 0.27 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.301 | mm | 0.149 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
