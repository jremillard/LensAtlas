# Projection television lens, 79.18 mm, F/0.96

- lens: US6768594B2/table-3
- source: US6768594B2
- example: Table 3 (Data No. 3), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 79.18
- f_number: 0.96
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

- Object at a distance of 870.406 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 63.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.182 | 7.35 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 190.786 | 12.613 | air | asphere |
| 3 | -313.608 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -223.586 | 0.1 | air | asphere |
| 5 | 76.279 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -555.563 | 12.68 | air |  |
| 7 | 9889.098 | 10 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -104.293 | 23.651 | air | asphere |
| 9 | -43.055 | 4.5 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -50.132 | 12.6 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.1357 | -9.7E-07 | -2.32E-09 | 1.29E-12 | -2.65E-16 | 1.74E-20 |
| 2 | 7.4209 | 1.42E-07 | -1.81E-09 | 2.4E-12 | -1.05E-15 | 1.81E-19 |
| 3 | -22.7609 | 2.16E-06 | 2.99E-10 | 5.37E-13 | -5.31E-16 | 1.02E-19 |
| 4 | 22.3997 | 1.28E-06 | -3.46E-10 | 2.36E-13 | -1.6E-16 | 3.7E-20 |
| 7 | 64560 | -1.57E-06 | 4.45E-10 | -1.11E-12 | 1.1E-15 | -3.2E-19 |
| 8 | 3.2279 | -1.09E-07 | 8.09E-10 | -1.51E-12 | 1.72E-15 | -5.51E-19 |
| 9 | 0.0807 | -9.2E-07 | -1.44E-09 | 2.4E-12 | -1.36E-15 | 2.06E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 2 | printed | Table 3: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints for every aspheric surface how deep it is at the rim (Tables 13 to 19). All
  surfaces here give those depths, which confirms the numbers and the signs.
- The patent prints the focal length 79.18 mm; the table gives 80.05 mm. The focal lengths of all
  five single lenses agree with Table 20 and the picture of the screen falls on the phosphor, so the
  table is kept and the printed focal length is not used as a check.
- A few percent of the light at the very rim of the F-number beam misses the focus. In such lenses
  the mounts cut it off.
- The table was read by an AI from the text of the patent and traced before it was taken.
