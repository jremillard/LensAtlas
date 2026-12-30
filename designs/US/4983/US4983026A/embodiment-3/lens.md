# Camera lens, 4 elements, 39 mm, f/2.88

- lens: US4983026A/embodiment-3
- source: US4983026A
- example: Table 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 2.88
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 4 elements and 1 aspheric surface. The focal length is 39 mm at f/2.88, with a half
field of 29 degrees.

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
- Half field: 29 degrees.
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
| 9 | infinity | 27.975 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.3431E-05 | 1.0377E-06 | -5.3948E-08 | 1.0882E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 27.975 | mm | 0.234 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the master lens group alone, the short focal length of the camera. With the converter
  behind it, it is embodiment-3-converter.
- The back focal length is that of 20 °C in Table 7. It counts from the last row of this table.
- US5086355A prints the same tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
