# Lithography lens for 248 nm, NA 0.4

- lens: US6710930B2/table-1
- source: US6710930B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.4
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for exposure machines with ultraviolet light of 248 nm, by Nikon, from the patent
"Illumination optical system and method of making exposure apparatus". The patent uses it to show
how small index changes inside the glass are canceled.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 110.81398 from surface 1.
- Stop: surface 31.
- Numerical aperture at the object 0.1.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2567.056 | 15 | 1.50839 | asphere |
| 2 | -256.49158 | 1 | air |  |
| 3 | 192.65125 | 48.63702 | 1.50839 |  |
| 4 | -861.44884 | 1 | air |  |
| 5 | 302.52998 | 38.77688 | 1.50839 |  |
| 6 | 128.72273 | 16.57298 | air |  |
| 7 | -353.74446 | 15 | 1.50839 | asphere |
| 8 | 150.13109 | 14.74738 | air |  |
| 9 | -331.08095 | 48.27062 | 1.50839 |  |
| 10 | 250.11152 | 26.53484 | air |  |
| 11 | -114.8827 | 16.52377 | 1.50839 |  |
| 12 | -573.62319 | 10.85812 | air |  |
| 13 | -298.86655 | 29.62395 | 1.50839 |  |
| 14 | -159.6271 | 2.68635 | air |  |
| 15 | 7690.886 | 40.43012 | 1.50839 |  |
| 16 | -273.30318 | 2.62944 | air |  |
| 17 | 890.96746 | 57.54386 | 1.50839 | asphere |
| 18 | -316.75427 | 29.18102 | air |  |
| 19 | 305.13587 | 75.71069 | 1.50839 |  |
| 20 | -824.2493 | 9.08297 | air |  |
| 21 | 187.59132 | 44.22802 | 1.50839 |  |
| 22 | 645.89151 | 9.03493 | air |  |
| 23 | 916.25554 | 17.09467 | 1.50839 |  |
| 24 | 123.79423 | 37.83706 | air |  |
| 25 | -198.70066 | 15 | 1.50839 |  |
| 26 | 181.97835 | 53.67063 | air |  |
| 27 | -123.95882 | 19.4228 | 1.50839 |  |
| 28 | -134.17246 | 11.97961 | air |  |
| 29 | -153.57992 | 50.55544 | 1.50839 |  |
| 30 | -193.60916 | 8.43569 | air |  |
| 31 | infinity | 4.8317 | air | stop |
| 32 | -1546.157 | 29.45051 | 1.50839 | asphere |
| 33 | -338.02569 | 1 | air |  |
| 34 | 177.03486 | 16.08219 | 1.50839 |  |
| 35 | 170.58898 | 19.34588 | air |  |
| 36 | 420.54438 | 72.69678 | 1.50839 |  |
| 37 | -612.39548 | 22.67121 | air |  |
| 38 | 312.58481 | 42.07355 | 1.50839 |  |
| 39 | 7405.964 | 6.57851 | air |  |
| 40 | 194.28671 | 40.21941 | 1.50839 |  |
| 41 | 390.43969 | 2.87885 | air |  |
| 42 | 112.26513 | 46.11446 | 1.50839 |  |
| 43 | 85.80816 | 37.73296 | air |  |
| 44 | 81.95548 | 18.45772 | 1.50839 |  |
| 45 | 148.20748 | 3.74773 | air |  |
| 46 | 217.07589 | 17.23691 | 1.50839 |  |
| 47 | 121.46206 | 5.87529 | air |  |
| 48 | 125.09232 | 20.12338 | 1.50839 |  |
| 49 | 1848.468 | 15.00012 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.349419E-10 | -6.70357E-14 | 1.41638E-17 | -1.07368E-21 |
| 7 | 0 | -3.37203E-10 | 2.10537E-13 | -5.48794E-17 | 5.16265E-21 |
| 17 | 0 | 1.65511E-11 | -1.83674E-15 | 1.08737E-19 | -2.6508E-24 |
| 32 | 0 | 5.244E-12 | -2.317E-16 | 5.459E-21 | -5.297E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.4. The one at the object is
  calculated with the magnification.
- Wavelength: the head of the table prints 284.4 nm. The index 1.50839 is that of quartz glass at
  248.4 nm, and 248.4 is used.
- Index: the patent also gives a very small change of the index inside each lens (N_2, N_4, N_6). It
  is left out here.
- With NA 0.4 the path difference on the axis is 0.076 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
