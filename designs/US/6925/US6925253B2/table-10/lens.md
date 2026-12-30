# Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.75-4.93, table 10

- lens: US6925253B2/table-10
- source: US6925253B2
- example: Table 10 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.9
- f_number: 2.75 to 4.93
- half_field_deg: 31.92 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 10 elements and 3 aspheric surfaces. The focal length is 5.3 to 15.9
mm at f/2.75 to 4.93, with a half field of 31.92 to 11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 2.75 | 31.92 | 16.998 | 4.65 | 1.2 | 2.424308 |
| 2 | 9.18 | 3.53 | 19.41 | 6.722 | 9.969 | 1.278 | 2.391706 |
| 3 | 15.9 | 4.93 | 11.4 | 0.8 | 19.257 | 1.365 | 2.356138 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.504 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 5.605 | 2.232 | air |  |
| 3 | 24.225 | 1.1 | 1.60602 / 57.8 | element 2 |
| 4 | 9.563 | 2.361 | air | asphere |
| 5 | 14.726 | 2.2 | 1.74077 / 27.8 | element 3 |
| 6 | 63.688 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 8.944 | 2 | 1.66549 / 55.4 | element 4, asphere |
| 9 | infinity | 1.252 | air |  |
| 10 | 10.015 | 2.227 | 1.6968 / 55.5 | element 5 |
| 11 | 37.148 | 0.98 | 1.80518 / 25.5 | element 6 |
| 12 | 5.577 | 1.016 | air |  |
| 13 | 18.019 | 1.8 | 1.60602 / 57.8 | element 7, asphere |
| 14 | -38.568 | d14 | air |  |
| 15 | 22.249 | 0.6 | 1.69895 / 30.1 | element 8 |
| 16 | 11.476 | 1.9 | 1.6968 / 55.5 | element 9 |
| 17 | -91.91 | d17 | air |  |
| 18 | infinity | 2.26 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.689155 | -3.85337E-04 | -1.18548E-05 | 3.3709E-07 | -1.71152E-08 |
| 8 | -0.275623 | -9.39764E-05 | 6.06321E-07 | -1.07678E-07 | 1.37704E-09 |
| 13 | 0 | -3.98965E-05 | 1.914E-06 | -4.94309E-07 | 6.45013E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Table 10 in text.md |
| f_2 | focal length | position 2 | 9.18 | mm | 0.0367 | printed | Table 10 in text.md |
| f_3 | focal length | position 3 | 15.9 | mm | 0.0636 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
