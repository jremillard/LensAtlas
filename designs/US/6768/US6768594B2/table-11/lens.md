# Projection television lens, 89.29 mm, F/1.07

- lens: US6768594B2/table-11
- source: US6768594B2
- example: Table 11 (Data No. 11), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.29
- f_number: 1.07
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

- Object at a distance of 1105.749 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 68.46.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.799 | 7.64 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 145.501 | 12.128 | air | asphere |
| 3 | -238.802 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -284.661 | 8.474 | air | asphere |
| 5 | 67.445 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -1119.491 | 17.092 | air |  |
| 7 | 1620.262 | 9.939 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -151.434 | 27.451 | air | asphere |
| 9 | -47.722 | 5.5 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -252.273 | 12.6 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.1056 | -1.48E-06 | -1.66E-09 | 1.06E-12 | -2.59E-16 | 2.8E-20 | -1.04E-24 |
| 2 | -1.4803 | -6.83E-07 | -1.53E-09 | 2.36E-12 | -1.11E-15 | 2.18E-19 | -9.87E-24 |
| 3 | 5.7831 | 2E-06 | 3.58E-10 | 5.75E-13 | -5.15E-16 | 1.05E-19 | -1.74E-24 |
| 4 | 15.6998 | 1.59E-06 | -3.23E-10 | 2.13E-13 | -1.76E-16 | 3.76E-20 | -3.76E-25 |
| 7 | -64750000000000 | -1.1E-06 | 1.6E-09 | -2.17E-12 | 1.91E-15 | -7.74E-19 | 8.65E-23 |
| 8 | 1.989 | 6.75E-07 | 4.32E-10 | 1.17E-12 | -1.44E-15 | 1.04E-18 | -2.83E-22 |
| 9 | -0.0371 | 7.47E-07 | -1.28E-09 | 2.15E-12 | -1.39E-15 | 4.46E-19 | -4.35E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.29 | mm | 0.36 | printed | head of Table 11 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 2 | printed | Table 11: the last surface is the phosphor |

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
