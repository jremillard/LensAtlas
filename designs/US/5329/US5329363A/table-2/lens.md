# Projection lens for a television tube, 67.1 mm, F/1

- lens: US5329363A/table-2
- source: US5329363A
- example: Table 2, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- half_field_deg: see the table
- magnification: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Projection lens systems
having reduced spherochromatism". It throws the picture of a bright one-color tube on a large
screen. A weak front lens with aspheres corrects the errors of the wide beam, the lenses in the
middle do the work, and a strong negative lens stands at the tube. The first lens is of styrene,
which spreads the colors more than acrylic, and this keeps the sharpness equal for red and blue. The
table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | F-number | half field (deg) | d12 | object distance |
|---|---|---|---|---|---|---|
| 1 | 67.1008 | -0.1079 | 1.02 | 43.6 | 23.88 | 687.2311 |
| 2 | 67.3756 | -0.0953 | 1.023 | 43.6 | 23.45 | 772.4752 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.244 | 8 | 1.59495 / 30.7 | asphere |
| 2 | 141.1455 | 8.5449 | air | asphere |
| 3 | -137.4052 | 10 | 1.49354 / 57.3 | asphere |
| 4 | -117.3871 | -3.3 | air | asphere |
| 5 | infinity | 3.8 | air |  |
| 6 | 69 | 20 | 1.64129 / 55.2 |  |
| 7 | -166.7425 | 0.5 | air |  |
| 8 | -157.4535 | 6 | 1.49354 / 57.3 | asphere |
| 9 | -264.4856 | 2.06896 | air | asphere |
| 10 | infinity | 4 | air |  |
| 11 | -271.4059 | 7 | 1.49354 / 57.3 | asphere |
| 12 | -86.5622 | d12 | air | asphere |
| 13 | -41.2206 | 4 | 1.49354 / 57.3 | asphere |
| 14 | -38.7 | 9 | 1.43300 / 50.0 | cooling liquid |
| 15 | infinity | 13.1 | 1.56600 / 50.0 | glass of the tube |
| 16 | -350 | 0.00089 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.2298E-06 | -9.9587E-10 | 8.9925E-14 | 8.8128E-17 | 1.5957E-20 | -6.2014E-24 |
| 2 | 0 | -1.005E-06 | 5.4724E-10 | -1.0328E-13 | 1.0912E-15 | -7.8095E-19 | 1.7139E-22 |
| 3 | 0 | 1.2975E-06 | 4.6849E-10 | -6.8257E-14 | -3.0102E-17 | -6.0051E-22 | -2.9973E-24 |
| 4 | 0 | 3.9001E-07 | -7.5235E-10 | 1.1379E-13 | 1.9801E-17 | 1.1792E-20 | -5.4463E-24 |
| 8 | 0 | 2.0724E-06 | 1.0003E-09 | -1.2379E-12 | 3.7628E-16 | 6.9378E-19 | -4.9507E-22 |
| 9 | 0 | 2.5733E-06 | -5.7329E-10 | 2.1886E-13 | -6.1474E-16 | -7.3049E-19 | 4.8423E-22 |
| 11 | 0 | -6.0886E-07 | -3.2887E-09 | 1.0661E-11 | -1.6754E-14 | -1.0759E-17 | -2.0292E-21 |
| 12 | 0 | -1.3415E-07 | 2.2549E-09 | -5.1248E-12 | 9.4682E-15 | -8.6153E-18 | 3.7008E-21 |
| 13 | 0 | -9.9693E-06 | 2.3092E-08 | -4.332E-11 | 3.7847E-14 | -1.2863E-17 | -8.4506E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.1008 | mm | 0.1342016 | printed | Table 2 |
| magnification_1 | magnification | position 1 | -0.1079 |  | 0.000432 | printed | Table 2 |
| bf_1 | paraxial image from the last surface of the table | position 1 | 0.00089 | mm | 0.2 | printed | Table 2 |
| f_2 | focal length | position 2 | 67.3756 | mm | 0.1347512 | printed | Table 2 |
| magnification_2 | magnification | position 2 | -0.0953 |  | 0.000381 | printed | Table 2 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 0.00089 | mm | 0.14 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: the patent prints the working F-number for the close screen, 1.13 and 1.12. Here it is
  divided by 1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
