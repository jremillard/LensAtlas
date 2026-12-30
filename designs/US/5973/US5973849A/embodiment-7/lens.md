# Three-group compact camera zoom with gradient glass, 38.9-133 mm, embodiment 7

- lens: US5973849A/embodiment-7
- source: US5973849A
- example: Embodiment 7
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for a compact camera. The first two lenses are single lenses of a glass whose
index changes with the distance from the axis. This saves lenses that would otherwise be needed
against color errors. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Field: image heights up to 21.6.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 38.9 | 3.6 | 2.364 | 23.204 | 5.7417 |
| 2 | 75.5 | 5.79 | 11.673 | 13.876 | 27.5126 |
| 3 | 133.2 | 8.94 | 17.187 | 8.5 | 60.395 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.338 | 2.723 | gradient 1 | asphere |
| 2 | 29.975 | d2 | air | asphere |
| 3 | -28.504 | 8.473 | gradient 2 | asphere |
| 4 | -12.202 | d4 | air | asphere |
| 5 | -13.226 | 2.5 | gradient 3 | asphere |
| 6 | -77.123 | d6 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -8.2445E-06 | -5.842E-08 | -6.692E-10 | -7.734E-12 | -7.49E-14 |
| 2 | 0 | -8.9565E-06 | -1.1364E-07 | -1.4265E-09 | -7.9825E-12 | 1.5285E-14 |
| 3 | 0 | -9.2407E-05 | 1.2823E-07 | -1.0094E-08 | 3.5499E-10 | -5.7203E-12 |
| 4 | 0 | -8.8335E-06 | -3.2982E-07 | -5.8897E-09 | -1.8343E-10 | 3.183E-12 |
| 5 | 0 | 1.6591E-04 | -7.4943E-07 | 4.527E-09 | -2.5022E-11 | 1.0431E-13 |
| 6 | 0 | -4.6558E-05 | 1.0056E-07 | -2.4196E-10 | 2.2951E-13 | 1.0685E-15 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 8.7183313E-04 | 5.0578397E-06 | 4.6270523E-08 | 3.512036E-10 |
| 1 | 0.6563 | 1.76781 | 8.4918329E-04 | 5.0139883E-06 | 4.4010744E-08 | 3.5099539E-10 |
| 1 | 0.4861 | 1.78333 | 9.1242012E-04 | 5.4899383E-06 | 4.3686896E-08 | 3.9752244E-10 |
| 2 | 0.5876 | 1.7725 | 1.2406871E-03 | 9.7227424E-06 | 8.8371284E-08 | 3.9395622E-09 |
| 2 | 0.6563 | 1.76781 | 1.2259353E-03 | 9.5783434E-06 | 8.8869189E-08 | 3.8829297E-09 |
| 2 | 0.4861 | 1.78333 | 1.2825405E-03 | 9.9520197E-06 | 9.0031109E-08 | 4.0624904E-09 |
| 3 | 0.5876 | 1.5168 | 2.4899355E-03 | 2.1553868E-07 | -5.58436E-09 | -7.8721214E-11 |
| 3 | 0.6563 | 1.51432 | 2.5023585E-03 | -3.4320938E-08 | -3.939835E-09 | -8.2440727E-11 |
| 3 | 0.4861 | 1.52237 | 2.4321654E-03 | 1.0907644E-06 | -9.8692456E-09 | -7.1862672E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | heading of the table |
| f_2 | focal length | position 2 | 75.5 | mm | 0.302 | printed | heading of the table |
| f_3 | focal length | position 3 | 133.2 | mm | 0.533 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
