# Camera lens, 9 elements, 1 mm, f/2

- lens: US12560783B2/table-17
- source: US12560783B2
- example: Table 17, in text.md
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
| 1 | 2.108 | 0.04 | 1.489 / 70 | element 1, asphere |
| 2 | 0.661 | 0.32 | air | asphere |
| 3 | 3.6 | 0.1 | 2.009 / 29 | element 2 |
| 4 | -14.938 | 0.12 | air |  |
| 5 | -0.81 | 0.03 | 1.704 / 30 | element 3 |
| 6 | 2.325 | 0.17 | 1.888 / 41 | element 4 |
| 7 | -0.986 | 0.14 | air |  |
| 8 | infinity | 0.22 | air |  |
| 9 | 0.963 | 0.11 | 1.489 / 70 | element 5, asphere |
| 10 | 1.381 | 0.08 | air |  |
| 11 | 3.577 | 0.07 | 1.694 / 31 | element 6 |
| 12 | infinity | 0.09 | air |  |
| 13 | 1.468 | 0.25 | 2.009 / 29 | element 7 |
| 14 | -0.738 | 0.04 | 1.816 / 23 | element 8 |
| 15 | 1.401 | 0.16 | air |  |
| 16 | -2.842 | 0.09 | 1.697 / 53 | element 9, asphere |
| 17 | -4.428 | 0.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.432677E-02 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1.097938E-01 | -2.915075E-01 | 6.657444E+00 | -3.354089E+01 | 8.543317E+01 |
| 9 | 0 | 7.816568E-02 | 3.71728E-02 | -1.842303E-01 | 0 | 0 |
| 16 | 0 | -1.04357E+00 | 2.017455E-01 | -2.088531E+01 | 8.095942E+01 | -2.228453E+02 |

| surface | C2 |
|---|---|
| 12 | -1.393289E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
