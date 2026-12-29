# Microscope objective, 12 elements, 143.51 mm, NA 0.04

- lens: US12535655B2/table-1
- source: US12535655B2
- example: Table 1
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 143.51
- numerical_aperture: 0.04
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Microscope objective". It has 12
elements and 3 aspheric surfaces. The focal length is 143.51 mm, the numerical aperture on the side
of the specimen 0.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.481.
- Field: image heights up to 8.451.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.571 | 4.13 | 1.43985 / 94.93 | element 1, patent surface 21 |
| 2 | -31.187 | 1.2 | 1.8976 / 37.13 | element 2, patent surface 20 |
| 3 | 31.187 | 0.2 | air | patent surface 19 |
| 4 | 8.025 | 3.35 | 1.58487 / 59.32 | element 3, asphere, patent surface 18 |
| 5 | -30 | 2.76 | air | asphere, patent surface 17 |
| 6 | -13.301 | 0.8 | 1.88815 / 40.76 | element 4, patent surface 16 |
| 7 | 4.463 | 3.25 | 1.59667 / 35.31 | element 5, patent surface 15 |
| 8 | -8.319 | 0.35 | air | patent surface 14 |
| 9 | -18.002 | 0.68 | 1.85646 / 40.78 | element 6, patent surface 13 |
| 10 | 3.73 | 3.66 | 1.67765 / 32.1 | element 7, patent surface 12 |
| 11 | -3.73 | 0.68 | 1.79196 / 47.37 | element 8, patent surface 11 |
| 12 | 32.773 | 7.22 | air | patent surface 10 |
| 13 | -14.846 | 1.1 | 1.80944 / 40.81 | element 9, asphere, patent surface 9 |
| 14 | 7.096 | 2.5 | 1.5343 / 48.84 | element 10, patent surface 8 |
| 15 | 46.993 | 7 | air | patent surface 7 |
| 16 | -56.368 | 3.68 | 1.6052 / 65.44 | element 11, patent surface 6 |
| 17 | -15.11 | 0.2 | air | patent surface 5 |
| 18 | -33.577 | 3.15 | 1.82017 / 46.62 | element 12, patent surface 4 |
| 19 | -17.033 | 3.3 | air | patent surface 3 |
| 20 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 21 | infinity | 0.26045 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -7.0046E-05 | -2.223E-07 | 1.826E-08 | 0 |
| 5 | 0 | 0.00025697 | -1.1691E-07 | -1.5505E-08 | 0 |
| 13 | 0 | 0.00018596 | -3.1883E-06 | 7.1835E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 143.51 | mm | 0.574 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 16 to 19 |  | 18.51 | mm | 0.148 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 13 to 15 |  | -9.25 | mm | 0.074 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 6 to 12 |  | -3.78 | mm | 0.0302 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 1 to 5 |  | 11.35 | mm | 0.0908 | printed | text or table, f4 or fG4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints that an image height of 8.8 is 83% of the largest one, with a tube lens
  of 180 mm.
