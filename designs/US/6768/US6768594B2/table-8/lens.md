# Projection television lens, 87.31 mm, F/1.07

- lens: US6768594B2/table-8
- source: US6768594B2
- example: Table 8 (Data No. 8), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 87.31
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

- Object at a distance of 1050.896 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 68.46.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 10 | 1.4924 / 57.9 | first lens, plastic, asphere |
| 2 | 183.411 | 10.69 | air | asphere |
| 3 | -247.993 | 10 | 1.4924 / 57.9 | second lens, plastic, asphere |
| 4 | -224.144 | 2.785 | air | asphere |
| 5 | 68.092 | 22 | 1.59137 / 61.25 | third lens, glass |
| 6 | -606.684 | 16.948 | air |  |
| 7 | 12802.927 | 10 | 1.4924 / 57.9 | fourth lens, plastic, asphere |
| 8 | -140.134 | 26.792 | air | asphere |
| 9 | -48.154 | 5.513 | 1.4924 / 57.9 | fifth lens, plastic, asphere |
| 10 | -173.882 | 12.6 | 1.44703 | cooling liquid |
| 11 | infinity | 14.1 | 1.56232 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number. The liquid and the front plate have only an index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.5035 | -1.56E-06 | -1.61E-09 | 1.07E-12 | -2.62E-16 | 2.61E-20 | -5.01E-25 |
| 2 | 2.3056 | -5.5E-07 | -1.51E-09 | 2.35E-12 | -1.13E-15 | 2.12E-19 | -6.42E-24 |
| 3 | 2.5268 | 2.09E-06 | 2.93E-10 | 5.53E-13 | -5.18E-16 | 1.06E-19 | -6.58E-25 |
| 4 | 18.0775 | 1.42E-06 | -2.66E-10 | 2.38E-13 | -1.68E-16 | 3.92E-20 | -7.18E-25 |
| 7 | -64750000000000 | -1.63E-06 | 1.27E-09 | -2.26E-12 | 2.07E-15 | -5.84E-19 | 6.91E-24 |
| 8 | 7.2557 | 2.13E-07 | 1.27E-10 | 1.09E-12 | -1.31E-15 | 1.17E-18 | -2.87E-22 |
| 9 | 0.1201 | -4.88E-07 | -9.34E-10 | 1.96E-12 | -1.57E-15 | 4.93E-19 | 1.64E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.31 | mm | 0.35 | printed | head of Table 8 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 2 | printed | Table 8: the last surface is the phosphor |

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
