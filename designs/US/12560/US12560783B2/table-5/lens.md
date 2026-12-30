# Camera lens, 8 elements, 1 mm, f/2

- lens: US12560783B2/table-5
- source: US12560783B2
- example: Table 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 32
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by an applicant the text does not name, from a patent on fixed focal length lenses
with a diffractive face. It has 8 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2,
with a half field of 32 degrees.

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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.212 | 0.03 | 1.489 / 70 | element 1, asphere |
| 2 | 0.523 | 0.11 | air |  |
| 3 | 1.116 | 0.07 | 2.06 / 27 | element 2 |
| 4 | 1.524 | 0.14 | air |  |
| 5 | -0.676 | 0.03 | 1.855 / 24 | element 3 |
| 6 | 1.778 | 0.16 | 2.009 / 29 | element 4 |
| 7 | -0.795 | 0.03 | air |  |
| 8 | infinity | 0.2 | air |  |
| 9 | 0.924 | 0.11 | 1.489 / 70 | element 5, asphere |
| 10 | infinity | 0.06 | air |  |
| 11 | 1.678 | 0.16 | 1.906 / 37 | element 6 |
| 12 | -0.716 | 0.09 | 1.727 / 29 | element 7 |
| 13 | 1.287 | 0.2 | air |  |
| 14 | -0.858 | 0.03 | 1.605 / 65 | element 8, asphere |
| 15 | -0.922 | 0.7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.43004E-01 | -1.130978E+00 | 2.571421E+00 | -2.611056E+01 | 5.085493E+01 |
| 9 | 0 | 1.543454E-01 | 8.154078E-01 | -1.947892E+00 | 0 | 0 |
| 14 | 0 | 4.7844E-01 | -9.154765E+00 | -7.196693E+00 | 5.922664E+01 | -8.976027E+02 |
| 15 | 0 | 1.764385E+00 | -5.506932E+00 | 2.727185E+00 | 6.413188E+01 | -2.424672E+02 |

| surface | C2 |
|---|---|
| 10 | -1.221032E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
