# Zoom lens, 9 elements, 3.8 to 19 mm, f/1.8 to 2.72

- lens: US8654450B2/table-19
- source: US8654450B2
- example: Table 19, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 19
- f_number: 1.8 to 2.72
- half_field_deg: 33.08 to 6.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zooms lens system and photographing
apparatus including the same". It has 9 elements and 2 aspheric surfaces. The focal length is 3.8 to
19 mm at f/1.8 to 2.72, with a half field of 33.08 to 6.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 3.8 | 1.8 | 33.083 | 0.65 | 12.9284 | 5.0638 | 3.1464 |
| 2 | 11.4 | 2.5142 | 11.1347 | 9.1709 | 4.4075 | 2.2871 | 5.9231 |
| 3 | 19 | 2.7181 | 6.774 | 12.4784 | 1.1 | 1.5 | 6.7102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.9203 | 0.65 | 1.8467 / 23.7848 | element 1 |
| 2 | 9.166 | 2.8267 | air |  |
| 3 | infinity | 5.5 | 1.9229 / 20.8804 |  |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 5.5 | 1.9229 / 20.8804 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | 19.9057 | 2.6445 | 1.6226 / 58.164 | element 2, asphere |
| 8 | -15.8959 | d8 | air |  |
| 9 | -19.5232 | 0.65 | 1.883 / 40.8054 | element 3 |
| 10 | 11.0072 | 0.8189 | air |  |
| 11 | -101.3319 | 0.65 | 1.618 / 63.3959 | element 4 |
| 12 | 6.8637 | 1.5465 | 1.9229 / 20.8804 | element 5 |
| 13 | 18.8729 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 8.7188 | 2.662 | 1.6584 / 50.8546 | element 6 |
| 16 | -8.2818 | 0.8 | 1.9108 / 35.25 | element 7 |
| 17 | -5629.9446 | d17 | air |  |
| 18 | 4.2746 | 3.0969 | 1.6063 / 63.711 | element 8 |
| 19 | -49.8266 | 0.796 | air |  |
| 20 | -12.1926 | 0.8627 | 1.817 / 24.2 | element 9 |
| 21 | 13.4082 | d21 | air | asphere |
| 22 | infinity | 2.12 | 1.5168 / 64.1983 |  |
| 23 | infinity | 1.6372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.229 | -1.8796E-05 | -1.7095E-07 | 1.6655E-09 | -1.448E-12 |
| 21 | 10 | 4.2222E-03 | 3.1092E-04 | -1.9492E-05 | 9.8502E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 11.4 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens with wide-angle, middle and telephoto positions.
