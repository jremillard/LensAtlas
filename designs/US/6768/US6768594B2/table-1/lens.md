# Projection television lens, 82.75 mm, F/0.99

- lens: US6768594B2/table-1
- source: US6768594B2
- example: Table 1 (Data No. 1), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.75
- f_number: 0.99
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

- Object at a distance of 862 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 68.58.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.526 | 7.35 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 164.603 | 13.43 | air | asphere |
| 3 | -284.661 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -236.537 | 4.03 | air | asphere |
| 5 | 69.18 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -1311.26 | 14.53 | air |  |
| 7 | 10000 | 10 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -132.174 | 25.46 | air | asphere |
| 9 | -46.797 | 4.5 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -50.132 | 12.6 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.0604 | -1.09E-06 | -2.19E-09 | 1.26E-12 | -2.84E-16 | 2.5E-20 |
| 2 | 0.0163 | -5.49E-08 | -2.02E-09 | 2.42E-12 | -1.02E-15 | 1.65E-19 |
| 3 | 0 | 2.11E-06 | 3.04E-10 | 5.59E-13 | -5.14E-16 | 1.08E-19 |
| 4 | 17.7867 | 1.41E-06 | -2.77E-10 | 2.34E-13 | -1.69E-16 | 3.96E-20 |
| 7 | 0 | -1.15E-06 | 6.63E-10 | -9.35E-13 | 1.11E-15 | -3.98E-19 |
| 8 | 0.4485 | 2.42E-07 | 1.09E-09 | -1.39E-12 | 1.75E-15 | -5.48E-19 |
| 9 | 0 | -9.95E-07 | -5.67E-10 | 2.07E-12 | -1.59E-15 | 4.45E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 2 | printed | Table 1: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints for every aspheric surface how deep it is at the rim (Tables 13 to 19). All
  surfaces here give those depths, which confirms the numbers and the signs.
- Surface 2, term E: the patent prints 1.85E-19. That makes the rim 1.7 mm too deep (8.60 instead of
  the printed 6.875 mm); with 1.65E-19 it is 6.98 mm. Most likely a misprint, corrected here.
- Surface 8: Table 18 gives a depth that belongs to a radius of -135.8 mm. The focal length of the
  fourth lens in Table 20 fits the printed -132.174, so that is kept.
- The patent prints the focal length 82.75 mm; the table gives 83.90 mm. The focal lengths of all
  five single lenses agree with Table 20 and the picture of the screen falls on the phosphor, so the
  table is kept and the printed focal length is not used as a check.
- A few percent of the light at the very rim of the F-number beam misses the focus. In such lenses
  the mounts cut it off.
- The table was read by an AI from the text of the patent and traced before it was taken.
