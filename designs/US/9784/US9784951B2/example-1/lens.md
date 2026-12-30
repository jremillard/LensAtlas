# Projection lens, 19 elements, 8.745 mm, f/2.8

- lens: US9784951B2/example-1
- source: US9784951B2
- example: Example 1, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.745
- f_number: 2.8
- half_field_deg: 57.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Imaging optical system utilizing a re-imaging method and
image projection apparatus including the same". It has 19 elements with 6 aspheric surfaces. The
focal length is 8.745 mm at f/2.8, with a half field of 57.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 840 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.35 | 3.5 | 1.8118 / 25.4 |  |
| 2 | 31.307 | 4.5 | air |  |
| 3 | 62.073 | 3.2 | 1.5852 / 59.4 | asphere |
| 4 | 12.344 | 34.27 | air | asphere |
| 5 | 274.905 | 2 | 1.8388 / 37.2 |  |
| 6 | 19.301 | 5.6 | 1.5971 / 67.7 |  |
| 7 | -15.621 | 0.95 | air |  |
| 8 | -13.472 | 1.5 | 1.8118 / 25.4 |  |
| 9 | 50.336 | 5.83 | 1.5971 / 67.7 |  |
| 10 | -22.244 | 0.5 | air |  |
| 11 | 94.153 | 7.71 | 1.4397 / 94.9 |  |
| 12 | -23.34 | 28.48 | air |  |
| 13 | 56.441 | 6.02 | 1.8155 / 22.8 |  |
| 14 | -1222.548 | 0.5 | air |  |
| 15 | 26.686 | 7.38 | 1.8118 / 25.4 |  |
| 16 | 44.485 | 19.75 | air |  |
| 17 | -51.973 | 2 | 1.5912 / 61.1 |  |
| 18 | 28.216 | 9.36 | air |  |
| 19 | -341.604 | 3 | 1.5181 / 64.1 | asphere |
| 20 | 48.327 | 8.43 | air | asphere |
| 21 | -330.075 | 8.22 | 1.8542 / 23.8 |  |
| 22 | -28.872 | 0.5 | air |  |
| 23 | 26.139 | 5.9 | 1.7758 / 49.6 |  |
| 24 | 69.577 | 16.92 | air |  |
| 25 | infinity | 7.49 | air | stop |
| 26 | -19.728 | 1.5 | 1.7038 / 30.1 |  |
| 27 | 27.913 | 3.9 | 1.5971 / 67.7 |  |
| 28 | -28.95 | 3.54 | air |  |
| 29 | -22.342 | 1.5 | 1.8388 / 37.2 |  |
| 30 | 40.198 | 6.62 | 1.5971 / 67.7 |  |
| 31 | -26.299 | 0.5 | air |  |
| 32 | 47.508 | 11.13 | 1.5971 / 67.7 |  |
| 33 | -34.679 | 0.5 | air |  |
| 34 | -110.021 | 4.78 | 1.7464 / 49.3 | asphere |
| 35 | -42.937 | 2.5 | air | asphere |
| 36 | infinity | 32 | 1.5181 / 64.1 | plane plate |
| 37 | infinity | 2 | air |  |
| 38 | infinity | 18 | 1.8119 / 25.4 | plane plate |
| 39 | infinity | 5.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.5934E-05 | -5.3719E-08 | 1.3976E-10 | -2.5252E-13 | 2.1773E-16 | -5.1783E-21 | -8.525E-23 |
| 4 | -0.62208 | -4.8889E-05 | 1.9998E-07 | -1.1098E-09 | 5.235E-12 | -2.5752E-14 | 6.6032E-17 | -6.8633E-20 |
| 19 | 0 | 7.9382E-05 | -1.6312E-07 | -8.4439E-10 | -5.2043E-12 | 9.4747E-14 | -3.9802E-16 | 5.8023E-19 |
| 20 | 0 | 9.039E-05 | -5.0593E-07 | 1.5511E-09 | -1.2019E-11 | 8.8554E-14 | -3.0403E-16 | 3.9255E-19 |
| 34 | 0 | -1.9458E-05 | -4.5035E-08 | 2.2329E-10 | -7.2439E-13 | 1.509E-15 | 2.3613E-18 | -7.3025E-21 |
| 35 | 0 | -1.098E-05 | -2.4944E-08 | 6.7109E-11 | 3.9244E-13 | -2.953E-15 | 9.8048E-18 | -1.0669E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.745 | mm | 0.035 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term C (y^8) of surface 35 is printed as -6.7109E-11. With +6.7109E-11 the
  picture is sharp over the whole field; with the minus sign it is badly blurred. The similar
  example 1 of US9958652B2 has a plus sign there.
- The table was read by an AI from the text of the patent and traced before it was taken.
