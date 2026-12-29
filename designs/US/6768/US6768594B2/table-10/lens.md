# Projection television lens, 83.85 mm, F/1.01

- lens: US6768594B2/table-10
- source: US6768594B2
- example: Table 10 (Data No. 10), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 83.85
- f_number: 1.01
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

- Object at a distance of 1044.755 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 68.46.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.631 | 7.076 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 128.327 | 12.89 | air | asphere |
| 3 | -290.988 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -228.167 | 2.758 | air | asphere |
| 5 | 71.333 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -888.869 | 18.419 | air |  |
| 7 | 906.304 | 10 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -110 | 24.819 | air | asphere |
| 9 | -46.469 | 5.5 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -11169.748 | 12.6 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0957 | -1.65E-06 | -1.62E-09 | 1.07E-12 | -2.62E-16 | 2.63E-20 | -5.16E-25 |
| 2 | 0.4893 | -5.99E-07 | -1.49E-09 | 2.38E-12 | -1.12E-15 | 2.14E-19 | -6.75E-24 |
| 3 | 6.2517 | 2.07E-06 | 3.1E-10 | 5.63E-13 | -5.14E-16 | 1.07E-19 | -7.16E-25 |
| 4 | 17.8616 | 1.46E-06 | -2.97E-10 | 2.25E-13 | -1.7E-16 | 3.98E-20 | 3.48E-25 |
| 7 | -64750000000000 | -1.75E-06 | 1.1E-09 | -2.35E-12 | 2.06E-15 | -5.56E-19 | -8.28E-24 |
| 8 | 5.9063 | 3.53E-07 | 1.19E-10 | 1.12E-12 | -1.32E-15 | 1.15E-18 | -2.86E-22 |
| 9 | -0.1718 | -6.39E-08 | -1.25E-09 | 2.25E-12 | -1.42E-15 | 4.29E-19 | -6.11E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.85 | mm | 0.34 | printed | head of Table 10 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 2 | printed | Table 10: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints for every aspheric surface how deep it is at the rim (Tables 13 to 19). All
  surfaces here give those depths, which confirms the numbers and the signs.
- In Tables 6 to 11 the patent prints the aspheric terms A to F with the opposite sign of Tables 1
  to 5. The depths of the surfaces and the focus on the axis prove it, so the signs are turned here.
- A few percent of the light at the very rim of the F-number beam misses the focus. In such lenses
  the mounts cut it off.
- The table was read by an AI from the text of the patent and traced before it was taken.
