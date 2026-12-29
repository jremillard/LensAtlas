# Zoom lens, 5 elements, 39 to 58.1 mm, f/5.4 to 8

- lens: US5386321A/example-1
- source: US5386321A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 58.1
- f_number: 5.4 to 8
- half_field_deg: 28.95 to 20.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and one
aspheric surface. The focal length is 39 to 58.1 mm at f/5.4 to 8, with a half field of 28.95 to
20.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39 | 5.4 | 28.95 | 13.2998 | 9.884378 |
| 2 | 47.6 | 6.6 | 24.4 | 7.6375 | 21.127875 |
| 3 | 58.1 | 8 | 20.4 | 3.0022 | 34.83972 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.8017 | 3 | 1.49216 / 57.5 | element 1 |
| 2 | 13.6639 | 2 | air | asphere |
| 3 | infinity | 1.8 | air | stop |
| 4 | -28.0821 | 1.499 | 1.68893 / 31.08 | element 2 |
| 5 | 133.4203 | 0.869 | air |  |
| 6 | 52.447 | 3.499 | 1.6516 / 58.52 | element 3 |
| 7 | -14.0091 | d7 | air |  |
| 8 | -23.674 | 2.998 | 1.53256 / 45.91 | element 4 |
| 9 | -19.081 | 6.82 | air |  |
| 10 | -16.796 | 1.6 | 1.60729 / 59.38 | element 5 |
| 11 | -140.712 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.3423 | -1.8567E-04 | -3.4568E-06 | -4.2417E-07 | 2.2258E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 47.6 | mm | 0.19 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 58.1 | mm | 0.232 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
