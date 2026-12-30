# Wafer-level camera lens, 4.03 mm, f/2.8

- lens: US8427571B2/example-1
- source: US8427571B2
- example: Example 1, in text.md
- type: camera lens, phone
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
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
| 1 | 0.988 | 0.447 | 1.51 / 60.0 | lens on wafer 1, asphere |
| 2 | infinity | 0.07 | 1.51 / 60.0 | buffer layer |
| 3 | infinity | 0.4 | 1.85 / 23.6 | glass wafer 1 |
| 4 | infinity | 0.114 | 1.57 / 40.5 | lens on wafer 1 |
| 5 | 3.169 | 0.374 | air | asphere |
| 6 | -2.007 | 0.076 | 1.57 / 40.5 | lens on wafer 2, asphere |
| 7 | infinity | 1.65 | 1.52 / 55.0 | glass wafer 2 |
| 8 | infinity | 0.07 | 1.57 / 40.5 | buffer layer |
| 9 | infinity | 0.5 | 1.57 / 40.5 | lens on wafer 2 |
| 10 | -1100 | 0.1 | air | asphere |
| 11 | infinity | 0.5 | 1.52 / 64.1 | cover glass |
| 12 | infinity | 0.199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0417 | -3.63E-03 | 2.3E-02 | -7.08E-02 | 1.14E-01 | 0 | 0 |
| 5 | 4.53 | 5.86E-02 | 3.9E-01 | -1.53E+00 | 3.62E+00 | 0 | 0 |
| 6 | 1.95 | -2.04E-01 | -6.08E-01 | 1.8E+00 | -5.198E+00 | 0 | 0 |
| 10 | -10 | 1.76E-02 | -4.6E-02 | 2.35E-02 | -7.35E-03 | 1.18E-03 | -7.46E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.056 | printed | lens table of the tables of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space is not in the table. It follows from the printed length of 4.50 mm: 0.199 mm of air
  behind the cover glass.
- The indices are printed with two decimals, so the focal length is off by up to 1 %.
- The focal length of the table is 4.073 mm, the patent prints 4.03 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
