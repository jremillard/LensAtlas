# Zoom lens, 6 elements, 4.75 to 12.82 mm, f/3.09 to 5.11

- lens: US7054072B2/table-9
- source: US7054072B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 12.82
- f_number: 3.09 to 5.11
- half_field_deg: 33.51 to 13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 4.75 to 12.82 mm at f/3.09 to 5.11, with a half field of
33.51 to 13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 4.75 | 3.09 | 33.51 | 9.547 | 5.769 |
| 2 | 7.95 | 3.89 | 20.6 | 3.9 | 8.187 |
| 3 | 12.82 | 5.11 | 13 | 0.725 | 11.901 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.5169 | 1 | 1.80025 / 40.8 | element 1 |
| 2 | 3.688 | 1.654 | air | asphere |
| 3 | 6.6959 | 1.248 | 1.84666 / 23.79 | element 2 |
| 4 | 14.498 | d4 | air |  |
| 5 | 5.0957 | 1.139 | 1.618 / 63.33 | element 3 |
| 6 | 7097.599 | 0.15 | air |  |
| 7 | 3.949 | 1.17 | 1.618 / 63.33 | element 4 |
| 8 | -47.1643 | 0.4 | 2.08165 / 30.29 | element 5 |
| 9 | 6.0943 | 0.571 | air |  |
| 10 | -42.0791 | 0.786 | 1.67407 / 55 | element 6, asphere |
| 11 | -26.7331 | d11 | air | asphere |
| 12 | infinity | 0.591 | 1.5 / 64 |  |
| 13 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.2064 | 4.1306E-03 | -8.3484E-05 | 2.0876E-06 | 1.382E-08 |
| 10 | -1 | 7.6989E-03 | 1.2038E-03 | 2.5461E-05 | -5.5427E-05 |
| 11 | -1 | 1.2474E-02 | 1.9681E-03 | 6.1522E-05 | -4.3647E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.212 | mm | 0.0288 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 7.95 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.631 | mm | 0.0385 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 12.82 | mm | 0.0513 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.345 | mm | 0.0534 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
