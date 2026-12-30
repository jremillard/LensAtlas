# Camera lens, 7 elements, 1 mm, f/2

- lens: US12560783B2/table-9
- source: US12560783B2
- example: Table 9, in text.md
- type: camera lens
- elements: 7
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
with a diffractive face. It has 7 elements and 3 aspheric surfaces. The focal length is 1 mm at f/2.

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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.52 | 0.09 | 1.959 / 30 | element 1, asphere |
| 2 | 2.797 | 0.02 | air |  |
| 3 | 1.594 | 0.02 | 1.816 / 23 | element 2 |
| 4 | 0.413 | 0.15 | air |  |
| 5 | 0.538 | 0.08 | 1.498 / 81 | element 3, asphere |
| 6 | infinity | 0.02 | air |  |
| 7 | infinity | 0.03 | air |  |
| 8 | -2.083 | 0.02 | 1.52 / 52 | element 4 |
| 9 | 0.532 | 0.05 | air |  |
| 10 | 1.79 | 0.31 | 1.758 / 52 | element 5 |
| 11 | -0.885 | 0.12 | air |  |
| 12 | -4.476 | 0.08 | 1.888 / 41 | element 6 |
| 13 | -0.793 | 0.1 | air |  |
| 14 | -0.352 | 0.02 | 1.624 / 36 | element 7, asphere |
| 15 | -1.558 | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.225511E-01 | -1.58044E+00 | -1.592637E+01 | 1.155127E+02 | -6.377694E+02 | 0 |
| 5 | 0 | 1.525217E-01 | 5.243852E+00 | 1.002054E+01 | 0 | 0 | 0 |
| 14 | 0 | 3.648403E+00 | 1.892784E+01 | -9.95266E+01 | 2.754833E+03 | -2.466843E+04 | 1.643722E+05 |

| surface | C2 |
|---|---|
| 6 | -1.712233E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
