# Camera lens, 8 elements, 1 mm, f/2

- lens: US12560783B2/table-1
- source: US12560783B2
- example: Table 1, in text.md
- type: camera lens
- elements: 8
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
with a diffractive face. It has 8 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2,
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
| 1 | 2.755 | 0.04 | 1.489 / 70 | element 1 |
| 2 | 0.674 | 0.44 | air | asphere |
| 3 | 3.841 | 0.13 | 2.009 / 29 | element 2 |
| 4 | -5.767 | 0.1 | air |  |
| 5 | -1.208 | 0.21 | 1.734 / 28 | element 3 |
| 6 | 2.465 | 0.16 | 1.888 / 41 | element 4 |
| 7 | -1.543 | 0.17 | air |  |
| 8 | infinity | 0.3 | air |  |
| 9 | 1.463 | 0.13 | 1.489 / 70 | element 5, asphere |
| 10 | infinity | 0.15 | air |  |
| 11 | 1.333 | 0.25 | 2.009 / 29 | element 6 |
| 12 | -1.148 | 0.04 | 1.816 / 23 | element 7 |
| 13 | 1.144 | 0.19 | air |  |
| 14 | -17.292 | 0.13 | 1.605 / 65 | element 8, asphere |
| 15 | -12.3 | 0.71 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.110307E-02 | 1.348E-02 | -8.416139E-01 | 4.158298E+00 | -9.074513E+00 |
| 9 | 0 | 1.637468E-01 | 2.273866E-02 | 3.578858E-01 | 0 | 0 |
| 14 | 0 | -1.623462E+00 | -1.51501E+00 | 7.071063E+00 | 1.280264E+00 | -2.239893E+01 |
| 15 | 0 | -8.01053E-01 | 1.747392E-01 | 5.955908E+00 | 1.235468E+01 | -4.160263E+01 |

| surface | C2 |
|---|---|
| 10 | -1.284465E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
