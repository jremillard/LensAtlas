# Camera lens, 9 elements, 1 mm, f/2

- lens: US12560783B2/table-15
- source: US12560783B2
- example: Table 15, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by an applicant the text does not name, from a patent on fixed focal length lenses
with a diffractive face. It has 9 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2,
with a half field of 42 degrees.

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
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.454 | 0.04 | 1.489 / 70 | element 1, asphere |
| 2 | 0.558 | 0.21 | air | asphere |
| 3 | 2.156 | 0.1 | 2.009 / 29 | element 2 |
| 4 | 13.237 | 0.12 | air |  |
| 5 | -0.85 | 0.04 | 1.704 / 30 | element 3 |
| 6 | 2.451 | 0.34 | 1.888 / 41 | element 4 |
| 7 | -1.1 | 0.05 | air |  |
| 8 | infinity | 0.19 | air |  |
| 9 | 1.088 | 0.11 | 1.489 / 70 | element 5, asphere |
| 10 | 7.668 | 0.04 | air |  |
| 11 | infinity | 0.07 | 1.694 / 31 | element 6 |
| 12 | infinity | 0.07 | air |  |
| 13 | 1.881 | 0.24 | 2.009 / 29 | element 7 |
| 14 | -0.776 | 0.09 | 1.816 / 23 | element 8 |
| 15 | 1.719 | 0.2 | air |  |
| 16 | -1.527 | 0.09 | 1.697 / 53 | element 9, asphere |
| 17 | -1.785 | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.084902E-01 | 0 | 0 | 0 | 0 |
| 2 | 0 | -7.014032E-02 | -4.914109E-02 | 1.77039E+00 | -2.229924E+01 | 9.405315E+01 |
| 9 | 0 | 1.337399E-01 | 3.345997E-01 | -8.064074E-01 | 0 | 0 |
| 16 | 0 | -1.122549E+00 | 8.788157E-01 | -3.33294E+01 | 1.561304E+02 | -4.509463E+02 |

| surface | C2 |
|---|---|
| 12 | -1.36991E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
