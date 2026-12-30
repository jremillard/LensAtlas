# Projection zoom lens with an image inside, 24 elements, 5.01 to 5.74 mm, f/2.39

- lens: US10288858B2/example-2
- source: US10288858B2
- example: Example 2, in text.md
- type: projection lens
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.01 to 5.74
- f_number: 2.39
- half_field_deg: 71.5 to 68.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens having a first
optical system formed on a magnification side, and a second optical system formed on the reduction
side, with an intermediate image formed therebetween, projection display device, and imaging
apparatus using the same". It has 24 elements with 6 aspheric surfaces. The focal length is 5.01 to
5.74 mm at f/2.39, with a half field of 71.5 to 68.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 34. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d16 | d22 | d24 | d45 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 2.39 | 71.5 | 4.31 | 52.09 | 9.4 | 1.08 | 1.678205 |
| 2 | 5.74 | 2.39 | 68.4 | 0.11 | 47.7 | 14.68 | 4.4 | 1.649805 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.4585 | 4.13 | 1.491 / 57.58 | asphere |
| 2 | -2492.2423 | 6.3937 | air | asphere |
| 3 | 71.7237 | 2.9137 | 1.8515 / 40.78 |  |
| 4 | 29.9559 | 10.6387 | air |  |
| 5 | 108.1162 | 2.1004 | 1.83481 / 42.72 |  |
| 6 | 20.662 | 12.1807 | air |  |
| 7 | -92.1384 | 1.6009 | 1.55032 / 75.50 |  |
| 8 | 378.6657 | 2.7362 | air |  |
| 9 | 43.2651 | 3.9999 | 1.497 / 81.54 | asphere |
| 10 | 40.7953 | 2.6336 | air | asphere |
| 11 | 1565.1006 | 3.3896 | 1.84666 / 23.78 |  |
| 12 | -256.9553 | d12 | air |  |
| 13 | 240.4734 | 5.0003 | 1.59522 / 67.73 |  |
| 14 | -71.3812 | 0.3991 | air |  |
| 15 | 143.7286 | 3.0663 | 1.497 / 81.54 |  |
| 16 | -201.9892 | d16 | air |  |
| 17 | 72.4159 | 11.8092 | 1.59522 / 67.73 |  |
| 18 | -54.204 | 0.4554 | air |  |
| 19 | 81.5854 | 15.0092 | 1.59522 / 67.73 |  |
| 20 | -32.3397 | 2.9407 | 1.76182 / 26.52 |  |
| 21 | 33.7812 | 11.2837 | 1.497 / 81.54 |  |
| 22 | -282.3515 | d22 | air |  |
| 23 | -37.7982 | 4.5822 | 1.84666 / 23.78 | asphere |
| 24 | -36.6855 | d24 | air | asphere |
| 25 | 134.0363 | 14.912 | 2.00178 / 19.32 |  |
| 26 | -121.6346 | 24.3251 | 1.95375 / 32.32 |  |
| 27 | -238.1156 | 24.8503 | air |  |
| 28 | 129.9653 | 2.999 | 1.741 / 52.64 |  |
| 29 | 32.766 | 17.5209 | 1.69895 / 30.05 |  |
| 30 | 247.6037 | 65.6077 | air |  |
| 31 | 98.0703 | 10.1673 | 1.84666 / 23.78 |  |
| 32 | -253.9366 | 50.0622 | air |  |
| 33 | 26.9766 | 2.5148 | 1.7645 / 49.10 |  |
| 34 | 43.1995 | 0.7055 | air |  |
| 35 | 33.8464 | 1.6955 | 1.54814 / 45.82 |  |
| 36 | 18.7407 | 9.9675 | air |  |
| 37 | -20.2502 | 1.8592 | 1.80518 / 25.46 |  |
| 38 | 97.8931 | 3.8648 | 1.53775 / 74.70 |  |
| 39 | -26.7859 | 0.396 | air |  |
| 40 | 114.2982 | 4.7411 | 1.497 / 81.54 |  |
| 41 | -27.9488 | 28.8959 | air |  |
| 42 | 67.4869 | 8.4171 | 1.89286 / 20.36 |  |
| 43 | -222.4731 | 13.1 | air |  |
| 44 | infinity | 32.3 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | d45 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.2912711 | 3.6032868E-04 | 1.7088675E-05 | -1.1416377E-06 | 1.820625E-08 | 3.7703402E-10 | -1.7095162E-11 | 5.7249127E-14 | 6.8472635E-15 | -1.0260434E-16 | -8.819088E-19 | 3.0310415E-20 | -8.7051173E-23 | -2.8690114E-24 | 2.1565712E-26 | 0 |
| 2 | -1851.0395 | 7.5422512E-04 | -1.7632704E-04 | 3.4717592E-05 | -4.8647529E-06 | 4.8039805E-07 | -3.3713768E-08 | 1.7127979E-09 | -6.3790552E-11 | 1.7437647E-12 | -3.4579173E-14 | 4.837238E-16 | -4.5227263E-18 | 2.5350813E-20 | -6.4395922E-23 | 0 |
| 9 | 0 | 0 | -4.8747698E-05 | -9.5877103E-07 | 4.3856206E-07 | -7.4477266E-09 | -1.6563913E-09 | 7.8448707E-11 | 1.0898149E-12 | -1.4893105E-13 | 3.0169808E-15 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 4.711295E-21 | -4.5332153E-05 | 1.0050798E-06 | 1.5474467E-07 | -2.8742778E-09 | -4.1544197E-10 | -4.6133847E-13 | 7.7799274E-13 | 5.5385687E-15 | -6.2417849E-16 | 0 | 0 | 0 | 0 | 0 |
| 23 | 0 | -8.9977541E-20 | 1.7904292E-05 | -5.5251603E-07 | -5.1436483E-08 | -5.961245E-09 | 5.0621949E-10 | 1.6210119E-11 | -2.2466291E-12 | 2.9799219E-14 | 3.8697521E-15 | -1.5654083E-16 | -2.6031413E-18 | 1.982051E-19 | 4.9078184E-22 | -8.2594729E-23 |
| 24 | 0 | -5.4377427E-20 | 2.4405835E-05 | -1.0218578E-06 | 1.3564014E-08 | -3.8700229E-09 | -3.3055796E-11 | 2.264338E-11 | -1.9703502E-13 | -4.3810046E-14 | 4.3052283E-16 | 4.3734812E-17 | -2.9203415E-19 | -2.2613412E-20 | 6.4484623E-23 | 4.7648289E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | Table 4 |
| f_2 | focal length | position 2 | 5.74 | mm | 0.023 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text does not give its place, and it does not say that the display side is telecentric.
  The stop is put where a ray that leaves the display parallel to the axis crosses the axis.
  Projectors with a prism in front of the display are usually built so, and the picture is sharp
  with it.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
