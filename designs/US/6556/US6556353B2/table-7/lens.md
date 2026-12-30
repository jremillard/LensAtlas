# Lithography lens for 157 nm, NA 0.82, table 7

- lens: US6556353B2/table-7
- source: US6556353B2
- example: Tables 7 and 8, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.82
- wavelength_um: 0.15762
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Projection optical system, projection exposure apparatus, and projection exposure method". Lenses
of calcium fluoride and lithium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 47.0085 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.205.
- Field: image heights up to 10.3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 13 | 1.559307 |  |
| 2 | 163.9744790121 | 22.2233 | air | asphere |
| 3 | -110 | 31.524 | 1.559307 |  |
| 4 | 1309.7024 | 8.6729 | air |  |
| 5 | -533.3504005462 | 49.9983 | 1.559307 | asphere |
| 6 | -192.9993 | 1 | air |  |
| 7 | -24591.6249 | 39.9873 | 1.559307 |  |
| 8 | -250.4844 | 1.0136 | air |  |
| 9 | 524.9113 | 40 | 1.48600 |  |
| 10 | -476.9535 | 29.1413 | air |  |
| 11 | 250.1273 | 49.6664 | 1.48600 |  |
| 12 | -995.9358 | 1.0197 | air |  |
| 13 | 160 | 50 | 1.48600 |  |
| 14 | infinity | 5.7813 | air |  |
| 15 | -828.9399515899 | 50 | 1.559307 | asphere |
| 16 | 141.3803 | 15.2837 | air |  |
| 17 | 1443.62 | 13.9389 | 1.559307 |  |
| 18 | 93.7861 | 73.1876 | air |  |
| 19 | -115.9482 | 49.9517 | 1.559307 |  |
| 20 | -200.0113 | 3.2043 | air |  |
| 21 | 1540.1438494355 | 13.4188 | 1.559307 | asphere |
| 22 | 173.1392 | 40.8651 | air |  |
| 23 | -139.0144 | 13 | 1.559307 |  |
| 24 | -498.0228492883 | 1.0018 | air | asphere |
| 25 | -1657.9961 | 44.976 | 1.48600 |  |
| 26 | -151.9461 | 1 | air |  |
| 27 | 18418.2668 | 40.1874 | 1.48600 |  |
| 28 | -250 | 1 | air |  |
| 29 | 731.9416 | 48.4169 | 1.48600 |  |
| 30 | -286.5709 | 1 | air |  |
| 31 | -311.8261 | 20 | 1.559307 |  |
| 32 | 299.5589 | 8.9374 | air |  |
| 33 | 419.5013 | 42.4661 | 1.48600 |  |
| 34 | -617.4548 | 5 | air |  |
| 35 | infinity | 5.0392 | air | stop |
| 36 | 672.4545 | 55.4673 | 1.48600 |  |
| 37 | -265.9995 | 1 | air |  |
| 38 | -361.4378 | 20.2571 | 1.559307 |  |
| 39 | 264.6026 | 8.5924 | air |  |
| 40 | 342.682 | 53.6958 | 1.48600 |  |
| 41 | -426.279 | 1.0766 | air |  |
| 42 | 252.2904 | 42 | 1.48600 |  |
| 43 | 3572.9998 | 1 | air |  |
| 44 | 215.7677 | 39.9999 | 1.48600 |  |
| 45 | 1650.3645 | 1 | air |  |
| 46 | 183.6896 | 42.7255 | 1.48600 |  |
| 47 | 583.1447831868 | 1.307 | air | asphere |
| 48 | 576.4084 | 49.8502 | 1.559307 |  |
| 49 | 4068.1827427688 | 1.0074 | air | asphere |
| 50 | 382.0188 | 49.9633 | 1.559307 |  |
| 51 | 794.0176 | 9.268125 | air |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.72431E-07 | 1.26326E-11 | -9.13755E-16 | 5.92353E-20 | -2.71986E-24 | 0 |
| 5 | 0 | -9.61981E-09 | 1.64503E-13 | 1.00819E-17 | -5.48244E-22 | 1.84903E-25 | 0 |
| 15 | 0 | 9.81895E-09 | -6.68314E-13 | 3.85998E-17 | -1.52515E-21 | 3.7901E-26 | -2.16775E-31 |
| 21 | 0 | 4.80843E-08 | 2.39534E-12 | 7.48626E-17 | 6.52727E-21 | -5.01082E-25 | 0 |
| 24 | 0 | 6.33703E-08 | -1.3583E-13 | -6.4903E-17 | 2.85755E-21 | 1.02489E-25 | 0 |
| 47 | 0 | 1.97953E-09 | 2.11738E-12 | -1.85924E-16 | 7.15242E-21 | -3.58848E-25 | 0 |
| 49 | 0 | -5.72773E-08 | 9.14803E-12 | -3.52325E-16 | -3.14111E-20 | 5.97152E-24 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.82. The one at the object is
  calculated with the magnification.
- Index: not printed. The value for calcium fluoride, 1.559307, is the usual one at 157.6 nm. That
  of lithium fluoride, 1.4860, gives the smallest path difference; the usual value is close to it.
- Field: the round image field has a diameter of 20.6 mm.
- Aspheres: the curvatures at the axis and the terms are in table 8.
- Last thickness: the patent prints 9.3388. The paraxial image of the table lies at 9.2681, and the
  last thickness is that.
- With NA 0.82 the path difference on the axis is 1.1 wavelengths. The table is printed with few
  digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
