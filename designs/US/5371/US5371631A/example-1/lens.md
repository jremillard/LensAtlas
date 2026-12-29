# Zoom lens, 9 elements, 21.003 to 34.99 mm, f/3.5 to 4.5

- lens: US5371631A/example-1
- source: US5371631A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.003 to 34.99
- f_number: 3.5 to 4.5
- half_field_deg: 46.01 to 32.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 9
elements and 3 aspheric surfaces. The focal length is 21.003 to 34.99 mm at f/3.5 to 4.5, with a
half field of 46.01 to 32.66 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 21.003 | 3.5 | 46.01 | 1 | 11.568 | 3.664203 |
| 2 | 27.1 | 4 | 39.71 | 1.372 | 5.556 | 13.583755 |
| 3 | 34.99 | 4.5 | 32.66 | 1.163 | 1 | 26.167186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.6804 | 1.7 | 1.6516 / 58.52 | element 1, asphere |
| 2 | 11.6436 | 3.278 | air |  |
| 3 | 19.2106 | 4.59 | 1.69895 / 30.12 | element 2 |
| 4 | -68.7283 | 2.558 | air |  |
| 5 | -34.1093 | 2.091 | 1.7555 / 25.07 | element 3 |
| 6 | 20.9693 | 2.703 | 1.788 / 47.83 | element 4 |
| 7 | -234.3802 | d7 | air |  |
| 8 | 113.9786 | 1.686 | 1.6968 / 56.49 | element 5 |
| 9 | -22.5115 | 0.245 | air |  |
| 10 | -15.8817 | 1.2 | 1.5927 / 35.29 | element 6 |
| 11 | -36.6614 | 1 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | -391.1775 | 3.629 | 1.6968 / 56.49 | element 7 |
| 14 | -16.8523 | d14 | air | asphere |
| 15 | -28.2063 | 2.433 | 1.6583 / 57.33 | element 8 |
| 16 | -17.3606 | 4.141 | air | asphere |
| 17 | -12.2378 | 1.7 | 1.6968 / 56.49 | element 9 |
| 18 | -121.9003 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.1957E-05 | 4.4268E-08 | -4.2272E-11 |
| 14 | 0 | 3.8032E-05 | -6.6067E-08 | 2.5255E-09 |
| 16 | 0 | -1.5073E-05 | 2.7241E-08 | -1.2063E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.003 | mm | 0.084 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 27.1 | mm | 0.108 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 34.99 | mm | 0.14 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
