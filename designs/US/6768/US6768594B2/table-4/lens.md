# Projection television lens, 72.64 mm, F/0.9

- lens: US6768594B2/table-4
- source: US6768594B2
- example: Table 4 (Data No. 4), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 72.64
- f_number: 0.9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a rear projection television with three picture tubes, by Hitachi. One glass lens does
most of the work, four plastic lenses with aspheric surfaces correct it. The last lens, the cooling
liquid and the front plate of the tube touch each other, and the phosphor is curved. The table runs
from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 861.545 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 68.58.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.433 | 7.35 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 164.575 | 11.785 | air | asphere |
| 3 | -277.03 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -224.449 | 3.032 | air | asphere |
| 5 | 76.145 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -447.756 | 16.951 | air |  |
| 7 | 209.361 | 10 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -123.88 | 26.138 | air | asphere |
| 9 | -46.345 | 4.5 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -50.132 | 12.6 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.4815 | -1.28E-06 | -2.25E-09 | 1.31E-12 | -2.54E-16 | 1.4E-20 |
| 2 | -6.4786 | -1.8E-07 | -1.82E-09 | 2.36E-12 | -1.05E-15 | 1.81E-19 |
| 3 | 2.6565 | 2.1E-06 | 4.03E-10 | 5.13E-13 | -5.75E-16 | 1.31E-19 |
| 4 | 18.6621 | 1.4E-06 | -2.81E-10 | 2.35E-13 | -1.67E-16 | 3.89E-20 |
| 7 | -1220000000000 | -1.25E-06 | 5.22E-10 | -1.23E-12 | 1.07E-15 | -2.78E-19 |
| 8 | 4.0747 | -7.31E-08 | 1.25E-09 | -1.95E-12 | 1.67E-15 | -4.27E-19 |
| 9 | 0.0862 | -1.25E-06 | -3.79E-10 | 1.88E-12 | -1.31E-15 | 3.04E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 7.5 | printed | Table 4: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints for every aspheric surface how deep it is at the rim (Tables 13 to 19). All
  surfaces here give those depths, which confirms the numbers and the signs.
- Surface 9: the patent prints the radius -48.345. The printed depth of the surface (Table 19) and
  the printed focal length of the fifth lens (Table 20) both give -46.345, which is used here.
- Surface 8, term A: the patent prints -7.31E-06. With -7.31E-08 the rim is 4.86 mm deep, as printed
  in Table 18 (4.858), and the light meets in one place; with the printed number it is 17.9 mm.
- The patent prints the focal length 72.64 mm; the table gives 74.22 mm. The focal lengths of all
  five single lenses agree with Table 20 and the picture of the screen falls on the phosphor, so the
  table is kept and the printed focal length is not used as a check.
- A few percent of the light at the very rim of the F-number beam misses the focus. In such lenses
  the mounts cut it off.
- The paraxial image is -6.6 mm away from the phosphor, but real rays meet on it. The cause is
  surface 7: its very large K makes the surface almost flat except in a tiny spot on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
