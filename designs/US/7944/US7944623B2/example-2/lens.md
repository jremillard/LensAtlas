# Projection lens, 13 elements, 7.083 mm

- lens: US7944623B2/example-2
- source: US7944623B2
- example: second embodiment, tables 2, 4 and 5, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very large field of view by Young Optics Inc. from the patent "Fixed-focus
lens". It has 13 elements. Light is traced from the screen to the light valve. The focal length is
7.083 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.839 | 5.482 | 1.491756 / 57.4 | element 1, asphere |
| 2 | 19.06 | 14.142 | air | asphere |
| 3 | 37.946 | 3.099 | 1.715493 / 50.9 | element 2 |
| 4 | 18.843 | 17.834 | air |  |
| 5 | -67.181 | 1.6 | 1.810563 / 40.4 | element 3 |
| 6 | 24.946 | 17.002 | air |  |
| 7 | 56.954 | 1.6 | 1.84666 / 23.8 | element 4 |
| 8 | 25.449 | 12.454 | 1.68904 / 29.8 | element 5 |
| 9 | -85.116 | 0.1 | air |  |
| 10 | 27.521 | 9.639 | 1.547657 / 46 | element 6 |
| 11 | -193.818 | 1.202 | air |  |
| 12 | 24.025 | 1.6 | 1.804 / 46.6 | element 7 |
| 13 | 14.543 | 2.503 | air |  |
| 14 | 21.834 | 3.528 | 1.661069 / 31.6 | element 8 |
| 15 | 42.652 | 5.722 | air |  |
| 16 | 35.315 | 4.603 | 1.511912 / 65.6 | element 9 |
| 17 | -15.634 | 3.089 | 1.804 / 46.6 | element 10 |
| 18 | 18.084 | 7.2 | 1.496999 / 81.5 | element 11 |
| 19 | -23.493 | 0.1 | air |  |
| 20 | infinity | 0.244 | air | stop |
| 21 | 36.237 | 1.6 | 1.834233 / 27.6 | element 12 |
| 22 | 16.113 | 5.181 | 1.496999 / 81.5 | element 13 |
| 23 | -19.48 | 21.5 | air |  |
| 24 | infinity | 3 | 1.48749 / 70.2 | cover glass |
| 25 | infinity | 0.483 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.77 | 3.92E-06 | -6.11E-09 | 7.11E-12 | -4.44E-15 | 1.53E-18 | -2.16E-22 |
| 2 | -1.16 | 1E-05 | -9.76E-09 | -1.68E-12 | -2.83E-15 | 5.99E-18 | -2.03E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.483 | mm | 0.07 | printed | lens table of second embodiment, tables 2, 4 and 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space 6 changes from 17.15 to 16.85 mm for focusing (table 5). The table holds one position. The
  aspheric terms are those of table 2: the text gives no other ones, and with them the light is
  sharp over the whole field.
- The focal length is not printed. It is calculated from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
