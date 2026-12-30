# Zoom lens, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-4
- source: US5541773A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 28.03 to 13.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 39.3 to 87.3 mm at f/3.6 to 8, with a half
field of 28.03 to 13.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 28.03 | 17.4323 | 8.636979 |
| 2 | 58.6 | 5.3 | 19.96 | 8.5296 | 28.60678 |
| 3 | 87.3 | 8 | 13.89 | 2.6627 | 57.76599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.0387 | 3 | 1.5254 / 56.25 | element 1, asphere |
| 2 | 16.3364 | 9.016 | air |  |
| 3 | 47.9732 | 1.5 | 1.84666 / 23.78 | element 2 |
| 4 | 25.2724 | 3.552 | 1.51821 / 65.04 | element 3 |
| 5 | -16.122 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -85.2106 | 3.8 | 1.59551 / 39.21 | element 4 |
| 8 | -17.2334 | 2.717 | air |  |
| 9 | -11.5051 | 1.5 | 1.6583 / 57.33 | element 5, asphere |
| 10 | 135.9149 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4063 | -4.24E-05 | -2.5743E-07 | -1.3347E-09 | -4.4132E-12 |
| 9 | -0.8476 | -1.7211E-05 | -1.3201E-07 | 1.3956E-09 | -7.7899E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 0.234 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 0.349 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.63 | mm | 0.0345 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.6 | mm | 0.114 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.76 | mm | 0.231 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 58.8391). The
  patent means something else, or the number was misread.
