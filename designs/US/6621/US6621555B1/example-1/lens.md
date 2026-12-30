# Lithography lens for 193 nm, NA 0.65, example 1

- lens: US6621555B1/example-1
- source: US6621555B1
- example: Numerical example 1, in text.md
- type: lithography, lenses
- elements: 15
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
manufacturing method". 15 lenses, many of them aspheric, so that fewer lenses are needed than usual.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 76.862 from surface 1.
- Stop: not given in the text. Use surface 20. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11.653 | 1.56020 |  |
| 2 | 279.569 | 18.972 | air |  |
| 3 | -2622.804 | 21.246 | 1.56020 |  |
| 4 | -245.2 | 1.501 | air |  |
| 5 | 334.793 | 35.026 | 1.56020 |  |
| 6 | -216.223 | 2.884 | air |  |
| 7 | 187.902 | 30.803 | 1.56020 | asphere |
| 8 | 226.893 | 60.089 | air | asphere |
| 9 | -363.644 | 9.31 | 1.56020 | asphere |
| 10 | 146.213 | 69.247 | air | asphere |
| 11 | -69.852 | 9.31 | 1.56020 |  |
| 12 | -2270.363 | 24.833 | air |  |
| 13 | -99.616 | 10.344 | 1.56020 |  |
| 14 | -944.909 | 19.845 | air |  |
| 15 | -2244.324 | 33.311 | 1.56020 |  |
| 16 | -216.071 | 1.001 | air |  |
| 17 | -4280.619 | 40 | 1.56020 |  |
| 18 | -219.092 | 1 | air | asphere |
| 19 | 618.763 | 39.293 | 1.56020 |  |
| 20 | -438.165 | 191.745 | air |  |
| 21 | 293.474 | 49.892 | 1.56020 | asphere |
| 22 | 7080.234 | 12.874 | air |  |
| 23 | 268.232 | 36.978 | 1.56020 | asphere |
| 24 | 10845.65 | 11.212 | air |  |
| 25 | 202.627 | 31.642 | 1.56020 |  |
| 26 | 570.37 | 2.341 | air |  |
| 27 | 189.128 | 46.339 | 1.56020 |  |
| 28 | 104.346 | 22.351 | air |  |
| 29 | 186.597 | 25.796 | 1.56020 | asphere |
| 30 | -3797.323 | 52.3 | air | asphere |

The number in the material column is the index at 193 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 2.689079E-08 | -5.292149E-13 | 1.962342E-17 | 2.767038E-20 | 3.787953E-24 | 1.184106E-28 | 0 |
| 8 | 0 | -6.588227E-09 | -6.091242E-12 | -9.30852E-17 | 1.893655E-19 | 6.022855E-24 | 0 | 0 |
| 9 | 0 | -3.950276E-08 | 1.205981E-11 | 5.668382E-15 | 1.18323E-19 | -7.189714E-23 | 0 | 0 |
| 10 | 0 | -6.257472E-08 | 1.521126E-11 | 5.82388E-15 | 1.753969E-19 | -7.106786E-23 | 1.589341E-26 | 0 |
| 18 | 0 | 2.091086E-08 | 4.059984E-13 | 4.107056E-18 | 4.476865E-23 | -5.385298E-27 | 1.570188E-31 | 0 |
| 21 | 0 | -3.374304E-09 | -5.446443E-13 | 5.223545E-18 | -2.024836E-22 | 3.514887E-27 | 6.967802E-33 | 0 |
| 23 | 0 | -2.358414E-08 | 3.158521E-13 | 1.026597E-18 | -3.097409E-23 | -3.613855E-27 | -3.55471E-32 | 0 |
| 29 | 0 | 3.74376E-08 | 4.26746E-12 | -2.378983E-16 | 1.24991E-19 | -2.330996E-23 | 2.649642E-27 | 0 |
| 30 | 0 | 7.790003E-09 | 7.967693E-13 | -2.008497E-16 | 1.636728E-20 | 4.394385E-24 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that both sides are telecentric. With the stop at
  surface 20 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Image distance: not printed. It follows from the printed total length of 1000 mm.
- Field: 27.3 mm is the diameter on the wafer. The height is half of it.
- With NA 0.65 the path difference on the axis is 0.3 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
