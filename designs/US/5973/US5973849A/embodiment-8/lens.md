# Three-group compact camera zoom with gradient glass, 38.9-133 mm, embodiment 8

- lens: US5973849A/embodiment-8
- source: US5973849A
- example: Embodiment 8
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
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

| position | focal length | F-number | d2 | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 38.9 | 3.6 | 5.758 | 19.841 | 5.69785 |
| 2 | 75.5 | 6.07 | 16.265 | 9.212 | 33.0992 |
| 3 | 133.2 | 9.75 | 22.316 | 3.5 | 74.9414 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.088 | 5 | gradient 1 | asphere |
| 2 | 40.656 | d2 | air | asphere |
| 3 | -45.3 | 13.648 | gradient 2 | asphere |
| 4 | -14.03 | d4 | air | asphere |
| 5 | -21.139 | 3.5 | 1.58340/30.23 | asphere |
| 6 | -17.534 | 2.63 | air | asphere |
| 7 | -16.607 | 1.5 | 1.61800/63.39 |  |
| 8 | 160.538 | d8 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.51E-06 | -1.6131E-08 | -1.1855E-10 | -1.3852E-14 | -4.5902E-15 | 0 | 0 |
| 2 | 0 | -6.8302E-06 | -1.9212E-08 | -1.0363E-10 | -9.1008E-13 | -2.6591E-15 | 0 | 0 |
| 3 | 0 | -5.655E-05 | 3.8336E-08 | -4.4156E-09 | 1.4054E-10 | -9.7367E-13 | 0 | 0 |
| 4 | 0 | -6.2875E-06 | -1.4073E-07 | -4.2397E-09 | 2.357E-11 | 5.9092E-14 | 0 | 0 |
| 5 | 0 | 2.8389E-05 | -6.7309E-07 | 9.9627E-09 | -2.275E-11 | -4.2019E-13 | 1.5142E-15 | 6.0271E-18 |
| 6 | 0 | 3.8741E-06 | -4.048E-07 | 5.3112E-09 | -3.3483E-11 | 3.1153E-13 | -3.0641E-15 | 1.1333E-17 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 6.9678777E-04 | 1.4099415E-06 | 4.7983916E-09 | -6.7577349E-12 |
| 1 | 0.6563 | 1.76781 | 6.8747827E-04 | 1.41452E-06 | 4.3814309E-09 | -5.7796225E-12 |
| 1 | 0.4861 | 1.78333 | 7.1673507E-04 | 1.5019614E-06 | 3.5576624E-09 | 3.6666818E-12 |
| 2 | 0.5876 | 1.7725 | 6.0292464E-04 | 4.7907787E-06 | 3.1048195E-08 | 9.9179977E-10 |
| 2 | 0.6563 | 1.76781 | 5.9514375E-04 | 4.6490074E-06 | 3.4475813E-08 | 9.289895E-10 |
| 2 | 0.4861 | 1.78333 | 6.2272401E-04 | 4.8578124E-06 | 3.7319388E-08 | 9.1475162E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | heading of the table |
| f_2 | focal length | position 2 | 75.5 | mm | 0.302 | printed | heading of the table |
| f_3 | focal length | position 3 | 133.2 | mm | 0.533 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A14 and A16 only twice below the columns of surfaces 4, 5 and 6. They belong to
  surfaces 5 and 6, as in the fourth embodiment, where every surface has a list of its own.
- The table was read by an AI from the text of the patent and traced before it was taken.
