# Camera lens, 13 elements, 65 mm

- lens: US7446944B2/lens-table-2
- source: US7446944B2
- example: second embodiment, Fig. 2A, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for film and high-resolution cameras by Carl Zeiss AG from the patent "Objective lens". Two
groups move by different amounts for focusing, so that the angle of view stays nearly the same. It
has 13 elements and one aspheric surface. The focal length is 65 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.551 | air | plane in front of the lens |
| 2 | 554.31 | 4.31 | 1.69901 / 30.13 | element 1 |
| 3 | 82.937 | 7.67 | air |  |
| 4 | 1539.9 | 8.05 | 1.80527 / 25.42 | element 2 |
| 5 | -185.67 | 4.67 | 1.81605 / 46.62 | element 3 |
| 6 | -188.36 | 7.281 | air |  |
| 7 | 52.33 | 16.11 | 1.61803 / 63.33 | element 4 |
| 8 | 11548 | 0.11 | air |  |
| 9 | 70.795 | 4.2 | 1.71743 / 29.62 | element 5 |
| 10 | 55.033 | 2.534 | air |  |
| 11 | 42.474 | 4.27 | 1.80527 / 25.42 | element 6 |
| 12 | 35.481 | 7.82 | 1.81605 / 46.62 | element 7 |
| 13 | 46.639 | 4.79 | air |  |
| 14 | 183.02 | 4.2 | 1.55839 / 54.01 | element 8 |
| 15 | 25.119 | 9.8 | air |  |
| 16 | infinity | 9.71 | air | stop |
| 17 | -23.041 | 4.2 | 1.65416 / 39.63 | element 9 |
| 18 | 39.525 | 16.23 | 1.61803 / 63.33 | element 10 |
| 19 | -44.668 | 0.35 | air |  |
| 20 | 64.473 | 10.02 | 1.60303 / 65.44 | element 11 |
| 21 | -240.57 | 0.21 | air |  |
| 22 | 466.39 | 7.51 | 1.60303 / 65.44 | element 12 |
| 23 | -88.45271 | 0.1 | air | asphere |
| 24 | 91.728 | 4.2 | 1.81605 / 46.62 | element 13 |
| 25 | 27.982 | 16.46 | 1.61803 / 63.33 | element 14 |
| 26 | -128.64 | 39.014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 2.316E-06 | -1.036E-09 | -7.878E-13 | 1.079E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65 | mm | 0.26 | printed | lens table of the second embodiment in text.md |
| bf | image distance | behind the last lens | 39.014 | mm | 0.156 | printed | last space of the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 20 is printed as 66.473. With it the focal length is 65.78 mm and the image lies 39.80 mm
  behind the lens, against 65.00 and 39.014 in the patent. Of all changes of one digit in the whole
  table only 64.473 gives both numbers (65.01 and 39.01 mm). It is used here.
- The aspheric constant B of surface 23 is printed as +1.036 x 10^-9. With this sign the light does
  not come together at apertures larger than f/4. With the minus sign it does, on the axis and over
  the field (a blur of about 0.04 mm at f/2.4), so the minus sign is used here. In the third
  embodiment a minus sign is lost in the same way.
- The table was read by an AI from the text of the patent and traced before it was taken.
