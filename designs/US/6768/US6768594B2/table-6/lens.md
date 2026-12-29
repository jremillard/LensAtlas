# Projection television lens, 82.5 mm, F/1

- lens: US6768594B2/table-6
- source: US6768594B2
- example: Table 6 (Data No. 6), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.5
- f_number: 1.0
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

- Object at a distance of 1013.3 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 68.46.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.842 | 7.21 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 138.843 | 13.29 | air | asphere |
| 3 | -284.661 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -236.537 | 3.3 | air | asphere |
| 5 | 66.88 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -1243.06 | 16.03 | air |  |
| 7 | 2142.18 | 10 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -124.511 | 24.87 | air | asphere |
| 9 | -46.797 | 4.5 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -50.132 | 12.6 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0604 | -1.66E-06 | -1.64E-09 | 1.07E-12 | -2.61E-16 | 2.68E-20 | -5.22E-25 |
| 2 | 0.0163 | -6.26E-07 | -1.5E-09 | 2.37E-12 | -1.13E-15 | 2.13E-19 | -6.29E-24 |
| 3 | 0 | 2.11E-06 | 3.04E-10 | 5.59E-13 | -5.14E-16 | 1.08E-19 | 0 |
| 4 | 17.7867 | 1.41E-06 | -2.77E-10 | 2.34E-13 | -1.69E-16 | 3.96E-20 | 0 |
| 7 | -64750000000000 | -1.66E-06 | 1.3E-09 | -2.22E-12 | 2.07E-15 | -6.02E-19 | -3.94E-24 |
| 8 | 6.0732 | 4.47E-07 | 2.18E-10 | 1.15E-12 | -1.27E-15 | 1.18E-18 | -3.28E-22 |
| 9 | 0 | -9.95E-07 | -5.67E-10 | 2.07E-12 | -1.59E-15 | 4.45E-19 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 2 | printed | Table 6: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints for every aspheric surface how deep it is at the rim (Tables 13 to 19). All
  surfaces here give those depths, which confirms the numbers and the signs.
- In Tables 6 to 11 the patent prints the aspheric terms A to F with the opposite sign of Tables 1
  to 5. The depths of the surfaces and the focus on the axis prove it, so the signs are turned here.
- The patent prints the focal length 82.5 mm; the table gives 83.55 mm. The focal lengths of all
  five single lenses agree with Table 20 and the picture of the screen falls on the phosphor, so the
  table is kept and the printed focal length is not used as a check.
- A few percent of the light at the very rim of the F-number beam misses the focus. In such lenses
  the mounts cut it off.
- The table was read by an AI from the text of the patent and traced before it was taken.
