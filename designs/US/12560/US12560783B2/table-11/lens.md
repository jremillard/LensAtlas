# Camera lens, 9 elements, 1 mm, f/2

- lens: US12560783B2/table-11
- source: US12560783B2
- example: Table 11, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 16
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by an applicant the text does not name, from a patent on fixed focal length lenses
with a diffractive face. It has 9 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2,
with a half field of 16 degrees.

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
- Half field: 16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.708 | 0.07 | 1.923 / 32 | element 1 |
| 2 | 3.729 | 0.01 | air |  |
| 3 | 0.37 | 0.07 | 1.571 / 71 | element 2 |
| 4 | 0.863 | 0.03 | air |  |
| 5 | 1.79 | 0.01 | 1.704 / 30 | element 3 |
| 6 | 0.299 | 0.17 | air |  |
| 7 | 0.478 | 0.05 | 1.519 / 64 | element 4, asphere |
| 8 | 3.159 | 0.02 | air |  |
| 9 | infinity | 0.01 | air |  |
| 10 | 63.491 | 0.01 | 1.816 / 23 | element 5 |
| 11 | 0.56 | 0.11 | air |  |
| 12 | 1.818 | 0.04 | 1.91 / 31 | element 6 |
| 13 | -2.123 | 0.05 | air |  |
| 14 | -0.705 | 0.01 | 1.498 / 81 | element 7 |
| 15 | 3.266 | 0.01 | air |  |
| 16 | 1.021 | 0.12 | 1.658 / 39 | element 8 |
| 17 | -0.543 | 0.2 | air |  |
| 18 | -0.255 | 0.01 | 1.697 / 53 | element 9, asphere |
| 19 | -0.442 | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 4.994023E-01 | 3.453017E+00 | 5.331842E+01 | -3.900157E+04 | 6.874722E+05 |
| 18 | 0 | 4.92277E+00 | 3.92085E+01 | 1.68378E+03 | 0 | 0 |

| surface | C2 |
|---|---|
| 8 | -2.219642E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
