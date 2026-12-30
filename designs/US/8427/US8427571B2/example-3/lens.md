# Wafer-level camera lens, 4.04 mm, f/2.8

- lens: US8427571B2/example-3
- source: US8427571B2
- example: Example 3, in text.md
- type: camera lens, phone
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.8
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Sony that is made on wafers: lens surfaces of resin are molded onto two glass
wafers, and the stack is then cut into single lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0423 | 0.491 | 1.51 / 60.0 | lens on wafer 1, asphere |
| 2 | infinity | 0.07 | 1.51 / 60.0 | buffer layer |
| 3 | infinity | 0.494 | 1.85 / 23.6 | glass wafer 1 |
| 4 | infinity | 0.07 | 1.51 / 60.0 | lens on wafer 1 |
| 5 | 2.867 | 0.438 | air | asphere |
| 6 | -2.279 | 0.07 | 1.57 / 40.5 | lens on wafer 2, asphere |
| 7 | infinity | 1.355 | 1.52 / 55.0 | glass wafer 2 |
| 8 | infinity | 0.07 | 1.57 / 40.5 | buffer layer |
| 9 | infinity | 0.591 | 1.57 / 40.5 | lens on wafer 2 |
| 10 | -1100 | 0.1 | air | asphere |
| 11 | infinity | 0.5 | 1.52 / 64.1 | cover glass |
| 12 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0917 | -8.24E-03 | -1.26E-02 | 3.52E-03 | 1.17E-03 | 0 | 0 |
| 5 | 5.56 | 7.74E-02 | 2.03E-01 | -4.98E-01 | 1.98E+00 | 0 | 0 |
| 6 | 0.643 | -2.19E-01 | -6.51E-02 | -3.18E-01 | -4.84E-01 | 0 | 0 |
| 10 | -10 | 5.94E-03 | -3.37E-02 | 2.19E-02 | -8.84E-03 | 1.77E-03 | -1.4E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.044 | printed | lens table of the tables of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space is not in the table. It follows from the printed length of 4.50 mm: 0.251 mm of air
  behind the cover glass.
- The indices are printed with two decimals, so the focal length is off by up to 1 %.
- Example 2 is left out: with its table the light on the axis does not come together in one point.
- The focal length of the table is 4.074 mm, the patent prints 4.04 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
