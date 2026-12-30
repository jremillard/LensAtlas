# Lithography lens for 193 nm, NA 0.65, example 6

- lens: US6621555B1/example-6
- source: US6621555B1
- example: Numerical example 6, in text.md
- type: lithography, lenses
- elements: 16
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
manufacturing method". 16 lenses, many of them aspheric, so that fewer lenses are needed than usual.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 98.214 from surface 1.
- Stop: not given in the text. Use surface 21. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66506.43 | 20.534 | 1.56020 |  |
| 2 | -200.815 | 1 | air |  |
| 3 | 247.178 | 24.228 | 1.56020 | asphere |
| 4 | -1273.958 | 1.799 | air | asphere |
| 5 | 171.546 | 22.308 | 1.56020 |  |
| 6 | 98.98 | 17.896 | air |  |
| 7 | 1182.942 | 11 | 1.56020 |  |
| 8 | 159.619 | 19.222 | air |  |
| 9 | -182.74 | 11 | 1.56020 | asphere |
| 10 | 207.068 | 86.213 | air | asphere |
| 11 | 500.819 | 43.015 | 1.56020 |  |
| 12 | -240.019 | 1 | air |  |
| 13 | 319.058 | 41.291 | 1.56020 | asphere |
| 14 | -365.817 | 1 | air | asphere |
| 15 | 229.84 | 28.376 | 1.56020 |  |
| 16 | -8803.339 | 46.316 | air |  |
| 17 | -264.505 | 11 | 1.56020 |  |
| 18 | 184.159 | 18.143 | air |  |
| 19 | -269.21 | 11 | 1.56020 | asphere |
| 20 | 112.292 | 140.901 | air | asphere |
| 21 | 1504.03 | 27.617 | 1.50140 | asphere |
| 22 | -325.399 | 1 | air | asphere |
| 23 | 287.965 | 37.52 | 1.50140 |  |
| 24 | -1646.618 | 63.842 | air |  |
| 25 | 291.973 | 40.105 | 1.50140 | asphere |
| 26 | -599.669 | 1 | air | asphere |
| 27 | 178.529 | 32.02 | 1.50140 |  |
| 28 | 557.997 | 1 | air |  |
| 29 | 120 | 47 | 1.56020 |  |
| 30 | 80.443 | 8.223 | air |  |
| 31 | 98.682 | 46.988 | 1.56020 |  |
| 32 | 164.043 | 38.229 | air |  |

The number in the material column is the index at 193 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.147054 | 2.855743E-08 | -1.036774E-12 | 1.275547E-16 | 4.593414E-20 | -9.393944E-25 | 1.747211E-27 | 0 |
| 4 | 0 | 1.336794E-08 | -1.397714E-12 | 3.702893E-16 | 6.224425E-20 | 1.068921E-26 | 1.606181E-27 | 0 |
| 9 | -0.2089679 | 1.000595E-08 | 7.735659E-12 | 1.330938E-15 | 3.122334E-19 | -8.18952E-23 | 5.998644E-27 | 0 |
| 10 | 1.063518 | 1.481255E-08 | 1.699184E-12 | 5.097592E-16 | 4.237075E-20 | -5.874433E-23 | 6.722456E-27 | 0 |
| 13 | -1.680764 | -5.776339E-09 | -1.14844E-12 | -2.490235E-17 | -5.24206E-22 | -4.318772E-26 | 1.62681E-30 | 0 |
| 14 | 1.88596 | -7.212811E-09 | -4.316706E-13 | -2.408691E-17 | 1.071687E-22 | 1.396749E-26 | -1.796726E-30 | 0 |
| 19 | -3.574249 | 2.409944E-08 | 4.315636E-13 | -3.840839E-16 | 1.186363E-19 | 1.073154E-23 | -1.635891E-27 | 0 |
| 20 | 0.09429294 | -3.335778E-10 | -1.425263E-11 | -6.427809E-16 | 9.891731E-20 | 3.76824E-24 | -1.287764E-27 | 0 |
| 21 | 21.84806 | 1.253508E-09 | 6.846267E-14 | 1.221954E-18 | 3.386655E-23 | -6.771036E-27 | 9.395056E-32 | 0 |
| 22 | -0.005933867 | 1.096606E-08 | 1.175524E-13 | 5.758625E-18 | 1.039016E-22 | -6.969503E-27 | -1.902148E-31 | 0 |
| 25 | -0.3712593 | -8.843257E-09 | -4.036554E-13 | 2.210059E-18 | -1.172535E-22 | 6.340859E-28 | -9.453066E-32 | 0 |
| 26 | -5.741502 | 1.687149E-10 | 2.510453E-14 | -2.894874E-18 | 1.807084E-22 | -6.85556E-27 | 5.347354E-32 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that both sides are telecentric. With the stop at
  surface 21 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints -2.490235e-011 for term C (r^8) of surface 13. The neighbors are near
  1e-17, and only with e-017 the light on the axis meets in one point. It is used.
- Image distance: not printed. It follows from the printed total length of 1000 mm.
- Field: 27.3 mm is the diameter on the wafer. The height is half of it.
- With this correction the path difference on the axis at NA 0.65 is 0.035 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
