# Lithography lens for 248 nm, NA 0.8, working example 2

- lens: US6259508B1/table-2a
- source: US6259508B1
- example: Tables 2A and 2B, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system and exposure apparatus and method". A high numerical aperture
with a few aspheric surfaces. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 56.937 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -255.794 | 13 | 1.50839 |  |
| 2 | 304.711 | 8.549 | air | asphere |
| 3 | 1523.076 | 26.352 | 1.50839 |  |
| 4 | -290.961 | 1 | air |  |
| 5 | 707.183 | 24.451 | 1.50839 |  |
| 6 | -337.153 | 1 | air |  |
| 7 | 342.978 | 29.211 | 1.50839 |  |
| 8 | -406.487 | 1 | air |  |
| 9 | 262.194 | 17 | 1.50839 |  |
| 10 | 192.603 | 6.83 | air |  |
| 11 | 282.569 | 31.441 | 1.50839 |  |
| 12 | -296.721 | 1 | air |  |
| 13 | -2000 | 12.774 | 1.50839 |  |
| 14 | 156.41 | 25.862 | air |  |
| 15 | -217.396 | 12 | 1.50839 |  |
| 16 | 193.187 | 23.071 | air |  |
| 17 | -229.962 | 12.5 | 1.50839 |  |
| 18 | 753.548 | 29.591 | air |  |
| 19 | -125.018 | 18 | 1.50839 |  |
| 20 | -470.631 | 6.215 | air |  |
| 21 | -322.848 | 29.532 | 1.50839 |  |
| 22 | -168.545 | 1 | air |  |
| 23 | infinity | 40.488 | 1.50839 |  |
| 24 | -267.922 | 1 | air |  |
| 25 | 2058.177 | 44.221 | 1.50839 |  |
| 26 | -319.862 | 1 | air |  |
| 27 | 308.013 | 47.495 | 1.50839 |  |
| 28 | -1379.214 | 1 | air |  |
| 29 | 171.065 | 46.313 | 1.50839 |  |
| 30 | 475.356 | 20.101 | air |  |
| 31 | 465.085 | 20.822 | 1.50839 |  |
| 32 | 118.145 | 46.805 | air |  |
| 33 | -210.732 | 12 | 1.50839 | asphere |
| 34 | 186.081 | 44.774 | air |  |
| 35 | -120.565 | 12.85 | 1.50839 |  |
| 36 | infinity | 11.978 | air |  |
| 37 | -477.987 | 39.928 | 1.50839 | asphere |
| 38 | -169.679 | 4.102 | air |  |
| 39 | infinity | 8.911 | air |  |
| 40 | 682.568 | 40.816 | 1.50839 |  |
| 41 | -391.897 | 0 | air |  |
| 42 | infinity | 9.07 | air | stop |
| 43 | 1500 | 49.868 | 1.50839 |  |
| 44 | -274.701 | 12.416 | air |  |
| 45 | -214.373 | 27.25 | 1.50839 |  |
| 46 | -282.422 | 10 | air |  |
| 47 | 260.913 | 40.405 | 1.50839 |  |
| 48 | 1226.772 | 1 | air |  |
| 49 | 188 | 39.907 | 1.50839 |  |
| 50 | 444.503 | 1 | air |  |
| 51 | 178 | 29.185 | 1.50839 |  |
| 52 | 308.504 | 1 | air |  |
| 53 | 149.159 | 33.191 | 1.50839 |  |
| 54 | 474.418 | 3.897 | air | asphere |
| 55 | 612.596 | 24.177 | 1.50839 |  |
| 56 | 65.478 | 6.451 | air |  |
| 57 | 66 | 60 | 1.50839 |  |
| 58 | 368.643 | 8.556 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.81013E-09 | 2.15522E-13 | 7.31492E-18 | -1.31012E-21 | 0 | 0 |
| 33 | 1.223505 | -1.41105E-08 | 3.15056E-12 | 5.33738E-17 | 6.14925E-22 | -3.11253E-25 | 1.59082E-29 |
| 37 | -0.445417 | -2.99871E-09 | -3.87784E-13 | 4.85381E-18 | -1.27131E-21 | 1.09975E-25 | -4.70926E-30 |
| 54 | 0 | 6.70585E-09 | 9.66412E-13 | -5.16458E-17 | 1.16221E-21 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Field: 26.4 mm is the diameter on the wafer. The height is half of it.
- The curvatures c printed next to the aspheric terms of some surfaces do not agree with the radii
  of the main table. The radii are right.
- With NA 0.8 the path difference on the axis is 0.061 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
