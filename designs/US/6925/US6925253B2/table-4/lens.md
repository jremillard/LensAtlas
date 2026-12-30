# Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.75-4.8, table 4

- lens: US6925253B2/table-4
- source: US6925253B2
- example: Table 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.9
- f_number: 2.75 to 4.8
- half_field_deg: 31.93 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 9 elements and 3 aspheric surfaces. The focal length is 5.3 to 15.9
mm at f/2.75 to 4.8, with a half field of 31.93 to 11.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 2.75 | 31.93 | 17.174 | 4.512 | 1.4 | 2.436332 |
| 2 | 9.18 | 3.47 | 19.42 | 6.932 | 9.33 | 1.446 | 2.421358 |
| 3 | 15.9 | 4.8 | 11.4 | 1.025 | 17.718 | 1.493 | 2.407336 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.509 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 5.731 | 2.228 | air |  |
| 3 | 49.402 | 1.06 | 1.60602 / 57.8 | element 2 |
| 4 | 8.567 | 2.162 | air | asphere |
| 5 | 13.079 | 2 | 1.74077 / 27.8 | element 3 |
| 6 | 63.33 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.297 | 2 | 1.60602 / 57.8 | element 4, asphere |
| 9 | infinity | 1.216 | air |  |
| 10 | 9.349 | 2.227 | 1.6968 / 55.5 | element 5 |
| 11 | 40.37 | 0.91 | 1.80518 / 25.5 | element 6 |
| 12 | 5.412 | 1 | air |  |
| 13 | 14.782 | 1.7 | 1.60602 / 57.8 | element 7 |
| 14 | -37.989 | d14 | air | asphere |
| 15 | 19.235 | 1.56 | 1.5168 / 64.2 | element 8 |
| 16 | -152.973 | d16 | air |  |
| 17 | infinity | 2.26 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.352447 | -3.61595E-04 | -1.06755E-05 | 3.65593E-07 | -1.52518E-08 |
| 8 | -0.0916294 | -1.41292E-04 | -5.99004E-07 | -2.10559E-07 | 9.17323E-09 |
| 14 | 0 | 7.70937E-05 | -5.76775E-06 | 1.61394E-06 | -1.34706E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 9.18 | mm | 0.0367 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 15.9 | mm | 0.0636 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
