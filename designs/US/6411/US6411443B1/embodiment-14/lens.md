# Zoom lens, 7 elements, 25.8 to 97 mm, f/4.6 to 9.5

- lens: US6411443B1/embodiment-14
- source: US6411443B1
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.8 to 97
- f_number: 4.6 to 9.5
- half_field_deg: 33.07 to 10.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 2 aspheric surfaces. The focal length is 25.8 to 97 mm at f/4.6 to 9.5, with a half field of
33.07 to 10.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 25.8 | 4.6 | 33.07 | 0.94023 | 2.21302 | 11.25002 | 4.65403 |
| 2 | 50 | 6.6 | 19.31 | 8.03156 | 6.82114 | 5.25611 | 20.34403 |
| 3 | 97 | 9.5 | 10.18 | 13.8515 | 10.36168 | 1.37851 | 48.97025 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.6127 | 1.4986 | 1.84666 / 23.78 | element 1 |
| 2 | -81.1028 | 0.0587 | air |  |
| 3 | 139.8794 | 3.3208 | 1.48749 / 70.23 | element 2 |
| 4 | -29.511 | d4 | air |  |
| 5 | 13.1607 | 1.9087 | 1.71736 / 29.51 | element 3 |
| 6 | 22.2256 | 4.8712 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -10.243 | 2.2655 | 1.80518 / 25.42 | element 4 |
| 9 | -16.1242 | 0.2483 | air |  |
| 10 | 26.839 | 3.7722 | 1.51633 / 64.14 | element 5 |
| 11 | -13.3135 | d11 | air | asphere |
| 12 | -10.9326 | 0.2775 | 1.52288 / 52.51 | element 6, asphere |
| 13 | -12.6856 | 1.25 | 1.755 / 52.32 | element 7 |
| 14 | -145400 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.0539 | -8.0346E-07 | 1.6995E-08 | -1.0963E-10 |
| 12 | -2.3032 | -6.616E-07 | 4.4871E-10 | -4.2205E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.103 | printed | lens table of Embodiment 14 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.07 deg, position 1 | 17.3 | mm | 0.346 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 15.6279). The
  patent means something else, or the number was misread.
