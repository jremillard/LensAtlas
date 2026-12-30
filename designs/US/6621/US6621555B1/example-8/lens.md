# Lithography lens for 193 nm, NA 0.65, example 8

- lens: US6621555B1/example-8
- source: US6621555B1
- example: Numerical example 8, in text.md
- type: lithography, lenses
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 193 nm, by Canon, from
the patent "Projection optical system and projection exposure apparatus with the same, and device
manufacturing method". 19 lenses, many of them aspheric, so that fewer lenses are needed than usual.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 65 from surface 1.
- Stop: not given in the text. Use surface 28. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -103485.23 | 17.433 | 1.56020 |  |
| 2 | -201.292 | 0.8 | air |  |
| 3 | 370.683 | 17.976 | 1.56020 | asphere |
| 4 | -407.2 | 30 | air |  |
| 5 | -456.784 | 11 | 1.56020 | asphere |
| 6 | 145.86 | 16.51 | air | asphere |
| 7 | -503.955 | 11 | 1.56020 |  |
| 8 | 203.717 | 34 | air |  |
| 9 | -424.708 | 21.358 | 1.56020 |  |
| 10 | -129.351 | 0.8 | air |  |
| 11 | 801.838 | 28.215 | 1.56020 | asphere |
| 12 | -175.733 | 20 | air |  |
| 13 | 159.132 | 11.676 | 1.56020 |  |
| 14 | 100.036 | 23.873 | air |  |
| 15 | -515.415 | 11 | 1.56020 |  |
| 16 | 178.045 | 27.455 | air |  |
| 17 | -115.893 | 11 | 1.56020 |  |
| 18 | 541.607 | 40.357 | air |  |
| 19 | -1434.439 | 37.615 | 1.56020 |  |
| 20 | -151.851 | 0.8 | air |  |
| 21 | 358.551 | 36.516 | 1.56020 |  |
| 22 | -463.136 | 0.8 | air | asphere |
| 23 | 165.301 | 40.791 | 1.56020 |  |
| 24 | 1423.496 | 53.909 | air |  |
| 25 | -2299.149 | 11 | 1.56020 |  |
| 26 | 121.688 | 38.458 | air |  |
| 27 | -170.387 | 11 | 1.56020 |  |
| 28 | 283.691 | 43.497 | air |  |
| 29 | 772.565 | 47 | 1.56020 |  |
| 30 | -258.987 | 35.908 | air |  |
| 31 | 377.097 | 34.035 | 1.56020 | asphere |
| 32 | -636.486 | 0.8 | air | asphere |
| 33 | 184.387 | 37.63 | 1.56020 |  |
| 34 | 702.528 | 5.509 | air |  |
| 35 | 150 | 44.788 | 1.56020 |  |
| 36 | 253.503 | 29.946 | air |  |
| 37 | 99.159 | 47 | 1.56020 | asphere |
| 38 | 110.423 | 43.545 | air | asphere |

The number in the material column is the index at 193 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.751774E-08 | -1.770975E-12 | 4.13813E-16 | -3.614801E-21 | 4.102479E-24 | -7.556172E-28 | 0 |
| 5 | 0 | 1.175464E-08 | -2.132585E-11 | -2.48564E-15 | 3.535714E-19 | 9.142663E-23 | -1.206849E-26 | 0 |
| 6 | 0 | 2.045218E-07 | -2.001742E-11 | -4.217326E-15 | -8.965853E-19 | 4.937104E-22 | -4.929568E-26 | 0 |
| 11 | 0 | 2.891834E-08 | 4.645221E-12 | -1.114191E-17 | -3.826417E-20 | 1.329561E-24 | 2.686166E-29 | 0 |
| 22 | 0 | 1.029482E-09 | -2.160423E-14 | 1.886393E-20 | 1.290161E-22 | -6.30131E-27 | 1.073452E-31 | 0 |
| 31 | 0 | -5.277072E-09 | 1.078635E-15 | 3.853875E-18 | -9.041445E-23 | -2.442106E-26 | 1.631503E-30 | 0 |
| 32 | 0 | 1.288563E-10 | 1.294359E-13 | 3.817123E-18 | 1.912098E-24 | -2.856921E-26 | 1.805409E-30 | 0 |
| 37 | 0 | 4.179479E-09 | 2.916225E-12 | 1.437591E-16 | 1.965879E-19 | -4.239874E-23 | 7.557044E-27 | 0 |
| 38 | 0 | 2.193704E-07 | 3.82186E-11 | 9.758402E-15 | 3.844117E-18 | -1.36415E-21 | 9.820195E-25 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that both sides are telecentric. With the stop at
  surface 28 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Image distance: not printed. It follows from the printed total length of 1000 mm.
- Field: 27.3 mm is the diameter on the wafer. The height is half of it.
- With NA 0.65 the path difference on the axis is 0.015 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
