# Zoom lens, 12 elements, 9.013 to 71.7 mm, f/2

- lens: US5719708A/embodiment-1
- source: US5719708A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.013 to 71.7
- f_number: 2
- half_field_deg: 25.1 to 3.11
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
2 aspheric surfaces. The focal length is 9.013 to 71.7 mm at f/2, with a half field of 25.1 to 3.11
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 9.013 | 2 | 25.1 | 1.5 | 36.5422 | 9.7755 | 14.741844 |
| 2 | 25.682 | 2 | 8.75 | 21.49 | 16.5616 | 6.5681 | 17.948454 |
| 3 | 71.705 | 2 | 3.11 | 36.093 | 2.0017 | 10.8647 | 13.621993 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.1572 | 1.8 | 1.85504 / 23.78 | element 1 |
| 2 | 41.7949 | 5.3 | 1.6052 / 65.48 | element 2 |
| 3 | -554.2452 | 0.1 | air |  |
| 4 | 40.876 | 3.8039 | 1.49845 / 81.61 | element 3 |
| 5 | 120.1971 | d5 | air |  |
| 6 | -817.2662 | 1 | 1.62032 / 63.39 | element 4 |
| 7 | 11.8578 | 4.4098 | air |  |
| 8 | -24.127 | 1 | 1.62032 / 63.39 | element 5 |
| 9 | 58.0078 | 0.2 | air |  |
| 10 | 24.7087 | 2.8 | 1.84281 / 21 | element 6 |
| 11 | 72.8448 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 14.9806 | 4.2686 | 1.6052 / 65.48 | element 7, asphere |
| 14 | -83.268 | 0.8091 | 1.64419 / 34.48 | element 8 |
| 15 | 35.0842 | d15 | air |  |
| 16 | 30.2694 | 2.608 | 1.65425 / 58.52 | element 9, asphere |
| 17 | 261.4063 | 0.1 | air |  |
| 18 | 34.2721 | 1 | 1.74706 / 27.79 | element 10 |
| 19 | 16.0616 | 5.2039 | 1.62032 / 63.39 | element 11 |
| 20 | -28.6026 | 0.1 | air |  |
| 21 | 18.6835 | 1.8251 | 1.63004 / 35.7 | element 12 |
| 22 | 11.5369 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.6231E-05 | -7.9602E-08 | -2.1577E-11 |
| 16 | 0 | -6.4532E-05 | -6.5869E-08 | -1.3014E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.013 | mm | 0.0361 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 25.682 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 71.705 | mm | 0.36 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the exponent of A8 at surface 13 without its minus sign, a fault of
  the text. It is read as negative.
- The patent also prints a last space D3' for each position, for an object at a finite distance. The
  spaces here are for an object at infinity.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
