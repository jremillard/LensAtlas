# Lithography lens for 193 nm, NA 0.65, example 2

- lens: US6621555B1/example-2
- source: US6621555B1
- example: Numerical example 2, in text.md
- type: lithography, lenses
- elements: 14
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
manufacturing method". 14 lenses, many of them aspheric, so that fewer lenses are needed than usual.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 76.729 from surface 1.
- Stop: not given in the text. Use surface 20. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10.63 | 1.56020 |  |
| 2 | 262.778 | 21.348 | air |  |
| 3 | -2352.332 | 24.105 | 1.56020 |  |
| 4 | -235.727 | 3.497 | air |  |
| 5 | 335.785 | 34.929 | 1.56020 |  |
| 6 | -219.548 | 1.21 | air |  |
| 7 | 174.011 | 30.803 | 1.56020 | asphere |
| 8 | 223.533 | 58.374 | air | asphere |
| 9 | -721.643 | 9.31 | 1.56020 | asphere |
| 10 | 117.483 | 67.811 | air | asphere |
| 11 | -72.728 | 9.31 | 1.56020 |  |
| 12 | 2719.24 | 25.453 | air |  |
| 13 | -98.805 | 10.344 | 1.56020 |  |
| 14 | -727.917 | 19.799 | air |  |
| 15 | -988.788 | 34.866 | 1.56020 |  |
| 16 | -181.841 | 1 | air |  |
| 17 | -63212.427 | 38.988 | 1.56020 | asphere |
| 18 | -248.015 | 1 | air | asphere |
| 19 | 652.25 | 39.209 | 1.56020 |  |
| 20 | -381.746 | 204.164 | air |  |
| 21 | 237.211 | 51.746 | 1.56020 | asphere |
| 22 | -534.246 | 11.973 | air | asphere |
| 23 | 175.589 | 33.761 | 1.56020 |  |
| 24 | 457.536 | 2.163 | air |  |
| 25 | 173.823 | 45.901 | 1.56020 |  |
| 26 | 104.356 | 22.473 | air |  |
| 27 | 183.135 | 47.09 | 1.56020 | asphere |
| 28 | -18395.03 | 41.19472 | air | asphere |

The number in the material column is the index at 193 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 2.602087E-08 | -9.861657E-13 | 1.543773E-16 | 3.406696E-20 | 8.828934E-24 | 6.065203E-29 | 0 |
| 8 | 0 | -4.996999E-09 | -7.964895E-12 | 3.960131E-16 | 2.894002E-19 | 8.27796E-24 | 0 | 0 |
| 9 | 0 | -9.044863E-08 | 1.795894E-11 | 1.168555E-14 | -1.916381E-19 | -1.939457E-22 | 0 | 0 |
| 10 | 0 | -9.122145E-08 | 2.63866E-11 | 1.484569E-14 | -3.164586E-19 | 1.54981E-22 | 1.589349E-26 | 0 |
| 17 | 0 | -2.313834E-09 | 4.776923E-13 | -1.219135E-17 | -8.487163E-22 | 2.904456E-26 | 0 | 0 |
| 18 | 0 | 1.619892E-08 | 6.583868E-13 | 5.134005E-18 | -1.010684E-23 | -7.20105E-26 | 2.156004E-30 | 0 |
| 21 | 0 | -2.460447E-08 | -8.025827E-14 | 5.851226E-19 | -6.974895E-23 | -8.625227E-27 | 8.632202E-32 | 0 |
| 22 | 0 | 4.392679E-09 | 1.790428E-13 | -3.31643E-18 | -7.037122E-23 | -2.921158E-28 | 0 | 0 |
| 27 | 0 | 6.116374E-09 | 1.014227E-11 | -1.144411E-16 | -1.547734E-19 | 2.856544E-23 | -1.501637E-27 | 0 |
| 28 | 0 | -3.758336E-08 | 2.767725E-11 | -1.049151E-14 | 2.230695E-18 | -2.036432E-22 | 0 | 0 |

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
- The index 1.55020 of one lens is a misprint for 1.56020, and the aspheric terms printed for
  surface 11 belong to surface 17, which the main table marks as aspheric. With both the light on
  the axis meets in one point.
- Image distance: not printed. It follows from the printed total length of 979 mm.
- Field: 27.3 mm is the diameter on the wafer. The height is half of it.
- Last thickness: the patent prints 41.014. The paraxial image of the table lies at 41.195, and the
  last thickness is that.
- With this correction the path difference on the axis at NA 0.65 is 0.053 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
