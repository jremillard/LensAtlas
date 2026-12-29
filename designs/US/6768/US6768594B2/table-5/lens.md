# Projection television lens, 67.24 mm, F/0.84

- lens: US6768594B2/table-5
- source: US6768594B2
- example: Table 5 (Data No. 5), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 67.24
- f_number: 0.84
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

- Object at a distance of 869.251 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 63.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.391 | 7.35 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 199.357 | 12.799 | air | asphere |
| 3 | -1322.507 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -301.112 | 0.38 | air | asphere |
| 5 | 93.952 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -171.334 | 19.376 | air |  |
| 7 | 133.901 | 10 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -128.965 | 17.64 | air | asphere |
| 9 | -37.553 | 4.5 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -50.132 | 12.6 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.1487 | -1.2E-06 | -2.22E-09 | 1.22E-12 | -3E-16 | 3.21E-20 |
| 2 | 10.4184 | 1.83E-07 | -1.99E-09 | 2.35E-12 | -1.07E-15 | 1.7E-19 |
| 3 | -398.4178 | 1.93E-06 | 2.98E-10 | 5.43E-13 | -5.19E-16 | 1.22E-19 |
| 4 | 24.4865 | 8.56E-07 | -3E-10 | 3.28E-13 | -1.24E-16 | 3E-20 |
| 7 | -13950000000 | -1.07E-06 | 4.79E-10 | -9.34E-13 | 5.9E-16 | -1.9E-19 |
| 8 | 4.5591 | -3.45E-07 | 1.29E-09 | -1.95E-12 | 1.54E-15 | -4.53E-19 |
| 9 | -0.1864 | -5.37E-07 | -6.54E-10 | 2.97E-12 | -2.62E-15 | -4.53E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 7.5 | printed | Table 5: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints for every aspheric surface how deep it is at the rim (Tables 13 to 19). All
  surfaces here give those depths, which confirms the numbers and the signs.
- Surface 9: the depth in Table 19 belongs to a radius of about -47.6 mm, not to the -37.553 mm of
  Table 5. The focal length of the fifth lens in Table 20 and the focus on the axis fit -37.553, so
  that is kept.
- The patent prints the focal length 67.24 mm; the table gives 68.63 mm. The focal lengths of all
  five single lenses agree with Table 20 and the picture of the screen falls on the phosphor, so the
  table is kept and the printed focal length is not used as a check.
- A few percent of the light at the very rim of the F-number beam misses the focus. In such lenses
  the mounts cut it off.
- The paraxial image is -7.0 mm away from the phosphor, but real rays meet on it. The cause is
  surface 7: its very large K makes the surface almost flat except in a tiny spot on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
