# Camera lens, 7 elements, 53.5 mm, f/4

- lens: US4983026A/embodiment-6-converter
- source: US4983026A
- example: Table 6 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.5
- f_number: 4
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 7 elements and 2 aspheric surfaces. The focal length is 53.5 mm at f/4, with a half
field of 22 degrees.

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
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.3 | 5 | 1.6968 / 56.47 | element 1 |
| 2 | 24.663 | 1.52 | air |  |
| 3 | -47.034 | 1.15 | 1.6727 / 32.22 | element 2 |
| 4 | 10.029 | 0.95 | air |  |
| 5 | 17.534 | 4 | 1.757 / 47.73 | element 3 |
| 6 | -17.534 | 0.1 | air |  |
| 7 | -20.071 | 1.3 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -91.526 | 1.3 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | 84.559 | 2 | 1.584 / 31 | element 5, asphere |
| 11 | -15.197 | 1 | air |  |
| 12 | -9.375 | 2.49 | 1.5927 / 35.29 | element 6 |
| 13 | -7.349 | 6.5 | 1.9006 / 37.76 | element 7 |
| 14 | -25.307 | 26.033 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -9.9057E-06 | -3.7897E-07 | 1.9095E-08 | 5.3082E-13 | -9.869E-17 |
| 10 | 0 | 1.523E-04 | 5.7175E-06 | -3.5672E-08 | -6.1445E-12 | -5.8938E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.5 | mm | 0.214 | printed | Table 6 in text.md |
| bf | paraxial focus from the last surface |  | 26.033 | mm | 0.321 | printed | Table 6 in text.md |
| ratio | power of the first converter lens divided by that of the whole converter |  | -3.17 |  | 0.006 | printed | values below Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The master lens group with the rear conversion lens group behind the stop, the long focal length
  of the camera. The master lens group alone is embodiment-6.
- The back focal length is that of 20 °C in Table 8. It counts from the last row of this table.
- US5086355A prints the same tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
