# Camera lens, 10 elements, 1 mm, f/2

- lens: US12560783B2/table-13
- source: US12560783B2
- example: Table 13, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 12
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by an applicant the text does not name, from a patent on fixed focal length lenses
with a diffractive face. It has 10 elements and one aspheric surface. The focal length is 1 mm at
f/2, with a half field of 12 degrees.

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
- Half field: 12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.666 | 0.05 | 1.961 / 32 | element 1 |
| 2 | 2.125 | 0.01 | air |  |
| 3 | 0.316 | 0.09 | 1.595 / 68 | element 2 |
| 4 | 0.752 | 0.04 | air |  |
| 5 | 0.794 | 0.01 | 1.734 / 28 | element 3 |
| 6 | 0.231 | 0.16 | air |  |
| 7 | 0.45 | 0.03 | 1.747 / 49 | element 4, asphere |
| 8 | 1.013 | 0.02 | air |  |
| 9 | infinity | 0.02 | air |  |
| 10 | -1.173 | 0.01 | 1.855 / 24 | element 5 |
| 11 | 0.407 | 0.07 | air |  |
| 12 | -2.117 | 0.01 | 1.662 / 51 | element 6 |
| 13 | 0.281 | 0.07 | 1.767 / 40 | element 7 |
| 14 | -1.367 | 0.01 | air |  |
| 15 | 0.747 | 0.01 | 1.816 / 23 | element 8 |
| 16 | 0.271 | 0.12 | 1.704 / 30 | element 9 |
| 17 | -0.36 | 0.01 | 1.489 / 70 | element 10 |
| 18 | -1.106 | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 2.314697E-01 | 2.394191E-01 | 1.779782E+02 |

| surface | C2 |
|---|---|
| 8 | -2.996823E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.03 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1 mm, as printed. Radii and distances have two or three
  decimals, so the image distance is rounded.
- Indices and Abbe numbers are for the e line (546.1 nm).
- The phase of the diffractive face is C1 r². It has the printed focal length, power = -2 C1.
- The table was read by an AI from the text of the patent and traced before it was taken.
