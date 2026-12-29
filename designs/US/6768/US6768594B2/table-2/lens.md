# Projection television lens, 81.34 mm, F/0.98

- lens: US6768594B2/table-2
- source: US6768594B2
- example: Table 2 (Data No. 2), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 81.34
- f_number: 0.98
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

- Object at a distance of 865.086 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 66.68.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.379 | 7.35 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 167.881 | 13.891 | air | asphere |
| 3 | -292.697 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -229.024 | 1.651 | air | asphere |
| 5 | 71.598 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -883.919 | 14.128 | air |  |
| 7 | 10000 | 10 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -119.682 | 24.695 | air | asphere |
| 9 | -45.286 | 4.5 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -50.132 | 12.8 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.0636 | -1.09E-06 | -2.19E-09 | 1.26E-12 | -2.83E-16 | 2.45E-20 |
| 2 | 0.9268 | -2.52E-08 | -2E-09 | 2.42E-12 | -1.02E-15 | 1.67E-19 |
| 3 | -0.2952 | 2.11E-06 | 2.99E-10 | 5.58E-13 | -5.14E-16 | 1.08E-19 |
| 4 | 18.2411 | 1.4E-06 | -2.73E-10 | 2.37E-13 | -1.68E-16 | 3.96E-20 |
| 7 | -80540 | -1.16E-06 | 5.98E-10 | -9.74E-13 | 1.11E-15 | -3.8E-19 |
| 8 | 1.5439 | 1.71E-07 | 1.03E-09 | -1.44E-12 | 1.73E-15 | -5.47E-19 |
| 9 | 0.0805 | -8.4E-07 | -7.53E-10 | 2.16E-12 | -1.54E-15 | 4.08E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 2 | printed | Table 2: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints for every aspheric surface how deep it is at the rim (Tables 13 to 19). All
  surfaces here give those depths, which confirms the numbers and the signs.
- The patent prints the focal length 81.34 mm; the table gives 82.50 mm. The focal lengths of all
  five single lenses agree with Table 20 and the picture of the screen falls on the phosphor, so the
  table is kept and the printed focal length is not used as a check.
- A few percent of the light at the very rim of the F-number beam misses the focus. In such lenses
  the mounts cut it off.
- The table was read by an AI from the text of the patent and traced before it was taken.
