# Camera lens, 7 elements, 58.5 mm, f/4.3

- lens: US4983026A/embodiment-3-converter
- source: US4983026A
- example: Table 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.5
- f_number: 4.3
- half_field_deg: 20.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 7 elements and 2 aspheric surfaces. The focal length is 58.5 mm at f/4.3, with a
half field of 20.25 degrees.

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
- Half field: 20.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.23 | 4.12 | 1.78831 / 47.32 | element 1 |
| 2 | 35.36 | 1.25 | air |  |
| 3 | -51.07 | 2.1 | 1.584 / 31 | element 2 |
| 4 | 15.22 | 2.14 | air |  |
| 5 | -29.3 | 2.34 | 1.4914 / 57.8 | element 3 |
| 6 | -14.98 | 0.33 | air |  |
| 7 | 14.62 | 2.22 | 1.4914 / 57.8 | element 4 |
| 8 | 31.78 | 2 | air | asphere |
| 9 | infinity | 1.4 | air | stop |
| 10 | -100 | 1.72 | 1.584 / 31 | element 5, asphere |
| 11 | -22 | 2.54 | air |  |
| 12 | -11.35 | 0.8 | 1.805 / 40.97 | element 6 |
| 13 | -89.79 | 0.17 | air |  |
| 14 | -132.01 | 2.52 | 1.54072 / 47.22 | element 7 |
| 15 | -20.17 | 32.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.3431E-05 | 1.0377E-06 | -5.3948E-08 | 1.0882E-09 |
| 10 | 0 | 6.0595E-05 | 5.3672E-09 | 1.8969E-08 | 4.9203E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.5 | mm | 0.234 | printed | Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 32.429 | mm | 0.351 | printed | Table 3 in text.md |
| ratio | power of the first converter lens divided by that of the whole converter |  | -1.5 |  | 0.006 | printed | values below Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The master lens group with the rear conversion lens group behind the stop, the long focal length
  of the camera. The master lens group alone is embodiment-3.
- The back focal length is that of 20 °C in Table 8. It counts from the last row of this table.
- US5086355A prints the same tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
