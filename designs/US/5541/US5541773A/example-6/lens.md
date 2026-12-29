# Zoom lens, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-6
- source: US5541773A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 28.96 to 13.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system". It has 5
elements and 3 aspheric surfaces. The focal length is 39.3 to 87.3 mm at f/3.6 to 8, with a half
field of 28.96 to 13.92 degrees. The table gives 3 positions.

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
| 1 | 39.3 | 3.6 | 28.96 | 17.5096 | 8.997869 |
| 2 | 58.6 | 5.3 | 20.25 | 8.6071 | 29.689886 |
| 3 | 87.3 | 8 | 13.92 | 2.7017 | 60.379274 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.553 | 2.972 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 23.1074 | 4.124 | air |  |
| 3 | 1807.4703 | 13.117 | 1.6825 / 44.65 | element 2 |
| 4 | -10.3061 | 1.5 | 1.84666 / 23.78 | element 3 |
| 5 | -16.9815 | 1.02 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -43.887 | 3.7 | 1.6398 / 34.48 | element 4 |
| 8 | -15.7475 | 2.98 | air | asphere |
| 9 | -12.6578 | 1.4 | 1.7865 / 50 | element 5, asphere |
| 10 | -436.8209 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.6861 | -3.3482E-05 | -1.9568E-07 | -1.1318E-09 | 6.4678E-12 |
| 8 | 0 | 4.6011E-05 | -4.3037E-07 | 7.8353E-09 | -3.5679E-11 |
| 9 | 0 | 7.0743E-05 | -1.8323E-07 | 6.1425E-09 | -1.5133E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 0.234 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.69 | mm | 0.119 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 0.349 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.39 | mm | 0.242 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the patent prints P = 0.10000 for surface 9. It is read as 0.10000 x 10, which gives a
  sharp image.
