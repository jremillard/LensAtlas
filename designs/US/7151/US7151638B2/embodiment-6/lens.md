# Zoom lens, 9 elements, 4.738 to 21.545 mm, f/3.61 to 4.8

- lens: US7151638B2/embodiment-6
- source: US7151638B2
- example: Tables 11, 11A and 12 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.738 to 21.545
- f_number: 3.61 to 4.8
- half_field_deg: 39.16 to 9.64
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming lens system and device using the zooming
lens system". It has 9 elements and 5 aspheric surfaces. The focal length is 4.738 to 21.545 mm at
f/3.61 to 4.8, with a half field of 39.16 to 9.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d3 | d8 | d9 | d14 | d16 | d18 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.738 | 0.6 | 10.083 | 4.076 | 3.075 | 2.597 | 0.8000326 | 3.61 | 39.16 |
| 2 | 10.103 | 7.679 | 4.179 | 2.608 | 6.493 | 2.591 | 0.7995258 | not given | not given |
| 3 | 21.545 | 15.059 | 1.2 | 1 | 10.666 | 2.553 | 0.8004315 | 4.8 | 9.64 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.565 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 12.194 | 3.9 | 1.72342 / 37.99 | element 2 |
| 3 | 58.393 | d3 | air |  |
| 4 | 70.501 | 0.84 | 1.835 / 42.98 | element 3, asphere |
| 5 | 4.859 | 2.42 | air |  |
| 6 | 24.219 | 2.54 | 1.76182 / 26.61 | element 4 |
| 7 | -9.529 | 0.74 | 1.835 / 42.98 | element 5 |
| 8 | -247.508 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 8.333 | 3.01 | 1.58913 / 61.25 | element 6, asphere |
| 11 | -10.376 | 0.1 | air | asphere |
| 12 | 12.42 | 2.34 | 1.755 / 52.32 | element 7 |
| 13 | -7.111 | 1.35 | 1.68893 / 31.16 | element 8 |
| 14 | 4.591 | d14 | air |  |
| 15 | 13.631 | 1.66 | 1.58913 / 61.25 | element 9, asphere |
| 16 | -45.606 | d16 | air |  |
| 17 | infinity | 0.9 | 1.5168 / 64.2 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.78565E-04 | -1.7539E-06 | 6.61261E-09 | 1.23143E-11 |
| 8 | 0 | -3.04E-04 | -7.18126E-06 | 1.05398E-07 | -2.21354E-08 |
| 10 | 0 | -6.40609E-04 | -7.03343E-06 | 8.98513E-07 | -9.73391E-08 |
| 11 | 0 | 2.20124E-04 | -8.24086E-06 | 1.09927E-06 | -1.05069E-07 |
| 15 | 0 | -5.79936E-05 | 8.76394E-06 | -2.58155E-07 | 4.31238E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.738 | mm | 0.019 | printed | Tables 11, 11A and 12 in text.md |
| f_2 | focal length | position 2 | 10.103 | mm | 0.0404 | printed | Tables 11, 11A and 12 in text.md |
| f_3 | focal length | position 3 | 21.545 | mm | 0.0862 | printed | Tables 11, 11A and 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
