# Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.79-4.91, table 7

- lens: US6925253B2/table-7
- source: US6925253B2
- example: Table 7 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.9
- f_number: 2.79 to 4.91
- half_field_deg: 31.94 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 9 elements and 3 aspheric surfaces. The focal length is 5.3 to 15.9
mm at f/2.79 to 4.91, with a half field of 31.94 to 11.4 degrees. The table gives 3 positions.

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
| 1 | 5.3 | 2.79 | 31.94 | 17.161 | 4.701 | 1.4 | 2.436312 |
| 2 | 9.18 | 3.55 | 19.4 | 6.913 | 9.502 | 1.439 | 2.423324 |
| 3 | 15.9 | 4.91 | 11.4 | 1 | 17.851 | 1.486 | 2.407382 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.216 | 1.1 | 1.60602 / 57.8 | element 1 |
| 2 | 6.009 | 2.232 | air | asphere |
| 3 | 126.054 | 1.06 | 1.6968 / 55.5 | element 2 |
| 4 | 10.493 | 2.358 | air |  |
| 5 | 12.417 | 2 | 1.74077 / 27.8 | element 3 |
| 6 | 39.817 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 7.452 | 2 | 1.60602 / 57.8 | element 4, asphere |
| 9 | infinity | 1.123 | air |  |
| 10 | 10.278 | 1.8 | 1.6968 / 55.5 | element 5 |
| 11 | 33.095 | 0.91 | 1.80518 / 25.5 | element 6 |
| 12 | 5.378 | 1 | air |  |
| 13 | 15.186 | 1.7 | 1.60602 / 57.8 | element 7 |
| 14 | -35.466 | d14 | air | asphere |
| 15 | 19.169 | 1.56 | 1.5168 / 64.2 | element 8 |
| 16 | -142.445 | d16 | air |  |
| 17 | infinity | 2.26 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.16819 | -1.21997E-04 | -7.99844E-06 | 2.6263E-07 | -9.14433E-09 |
| 8 | -0.082258 | -1.97935E-04 | -4.6492E-07 | -3.66489E-07 | 1.76843E-08 |
| 14 | 0 | 7.30266E-05 | 3.24E-06 | 4.58094E-07 | -6.53756E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 9.18 | mm | 0.0367 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 15.9 | mm | 0.0636 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
