# Camera lens, 9 elements, 1 mm, f/2

- lens: US12560783B2/table-7
- source: US12560783B2
- example: Table 7, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by an applicant the text does not name, from a patent on fixed focal length lenses
with a diffractive face. It has 9 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5461 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.532 | 0.08 | 1.91 / 31 | element 1, asphere |
| 2 | 0.948 | 0.04 | air |  |
| 3 | 0.56 | 0.02 | 1.972 / 17 | element 2 |
| 4 | 0.396 | 0.17 | air |  |
| 5 | 0.546 | 0.08 | 1.518 / 64 | element 3, asphere |
| 6 | infinity | 0.01 | air |  |
| 7 | 3.795 | 0.02 | 1.551 / 46 | element 4 |
| 8 | 0.516 | 0.05 | air |  |
| 9 | infinity | 0.03 | air |  |
| 10 | -1.245 | 0.06 | 1.597 / 35 | element 5 |
| 11 | 0.478 | 0.12 | 1.961 / 32 | element 6 |
| 12 | -1.285 | 0.02 | air |  |
| 13 | -1.36 | 0.05 | 1.652 / 34 | element 7 |
| 14 | 0.997 | 0.18 | 1.888 / 41 | element 8 |
| 15 | -1.269 | 0.14 | air |  |
| 16 | -0.4 | 0.02 | 1.933 / 21 | element 9 |
| 17 | -0.605 | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.015862E-01 | -9.283949E-01 | -1.282139E+01 | 6.111922E+01 | -3.499943E+02 |
| 5 | 0 | 1.963632E-01 | 2.444841E+00 | 3.582799E+01 | 0 | 0 |

| surface | C2 |
|---|---|
| 6 | -1.826613E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
