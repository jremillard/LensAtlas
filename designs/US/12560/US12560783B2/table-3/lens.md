# Camera lens, 8 elements, 1 mm, f/2

- lens: US12560783B2/table-3
- source: US12560783B2
- example: Table 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by an applicant the text does not name, from a patent on fixed focal length lenses
with a diffractive face. It has 8 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2,
with a half field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.37 | 0.04 | 1.489 / 70 | element 1, asphere |
| 2 | 0.542 | 0.24 | air | asphere |
| 3 | 2.501 | 0.1 | 2.009 / 29 | element 2 |
| 4 | 21.684 | 0.15 | air |  |
| 5 | -0.835 | 0.04 | 1.704 / 30 | element 3 |
| 6 | 2.556 | 0.29 | 1.888 / 41 | element 4 |
| 7 | -1.101 | 0.09 | air |  |
| 8 | infinity | 0.19 | air |  |
| 9 | 1.139 | 0.18 | 1.489 / 70 | element 5, asphere |
| 10 | infinity | 0.07 | air |  |
| 11 | 1.828 | 0.24 | 2.009 / 29 | element 6 |
| 12 | -0.856 | 0.04 | 1.816 / 23 | element 7 |
| 13 | 1.765 | 0.23 | air |  |
| 14 | -1.78 | 0.04 | 1.605 / 65 | element 8, asphere |
| 15 | -2.318 | 0.74 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.182192E-01 | 0 | 0 | 0 | 0 |
| 2 | 0 | -1.010348E-01 | -4.142801E-02 | -2.99627E+00 | 1.143157E+01 | -2.860168E+01 |
| 9 | 0 | 1.620087E-01 | 2.928861E-01 | -7.015415E-01 | 0 | 0 |
| 14 | 0 | -1.010069E+00 | -4.913396E-01 | -1.333052E+01 | 4.304875E+01 | -1.675027E+02 |

| surface | C2 |
|---|---|
| 10 | -1.239939E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the aspheric terms names K10, the lens table K09.
- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
