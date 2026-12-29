# Microscope objective, 13 elements, 143.68 mm, NA 0.039

- lens: US12535655B2/example-2
- source: US12535655B2
- example: Example 2
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 143.68
- numerical_aperture: 0.039
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Microscope objective". It has 13
elements and 4 aspheric surfaces. The focal length is 143.68 mm, the numerical aperture on the side
of the specimen 0.039.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.207.
- Field: image heights up to 8.461.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.22 | 4.36 | 1.43985 / 94.93 | element 1, patent surface 23 |
| 2 | -17.83 | 0.7 | 1.88815 / 40.76 | element 2, patent surface 22 |
| 3 | 71.094 | 0.2 | air | patent surface 21 |
| 4 | 10.131 | 3.22 | 1.58547 / 59.38 | element 3, asphere, patent surface 20 |
| 5 | -22.986 | 3.39 | air | asphere, patent surface 19 |
| 6 | -21.127 | 0.6 | 1.83945 / 42.74 | element 4, patent surface 18 |
| 7 | 4.775 | 2.9 | 1.59667 / 35.31 | element 5, patent surface 17 |
| 8 | -8.344 | 0.2 | air | patent surface 16 |
| 9 | -13.701 | 0.6 | 1.88815 / 40.76 | element 6, patent surface 15 |
| 10 | 4.4 | 3.8 | 1.59667 / 35.31 | element 7, patent surface 14 |
| 11 | -3.638 | 0.65 | 1.82017 / 46.62 | element 8, patent surface 13 |
| 12 | -42.479 | 6.64 | air | patent surface 12 |
| 13 | -19.999 | 0.95 | 1.8976 / 37.13 | element 9, patent surface 11 |
| 14 | 7.5 | 2.7 | 1.67765 / 32.1 | element 10, patent surface 10 |
| 15 | -69.025 | 2.1 | air | patent surface 9 |
| 16 | -9.336 | 1.5 | 1.81078 / 40.93 | element 11, asphere, patent surface 8 |
| 17 | -22.5 | 5 | air | asphere, patent surface 7 |
| 18 | -28.171 | 2.4 | 1.82017 / 46.62 | element 12, patent surface 6 |
| 19 | -15.738 | 0.2 | air | patent surface 5 |
| 20 | -30.523 | 4 | 1.82017 / 46.62 | element 13, patent surface 4 |
| 21 | -14.428 | 3.1 | air | patent surface 3 |
| 22 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 23 | infinity | -0.00805 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -0.00010692 | -1.2642E-06 | -1.027E-08 | 0 |
| 5 | 0 | 9.4556E-05 | -9.3031E-07 | 4.8606E-09 | 0 |
| 16 | 0 | 0.00054503 | 5.1281E-06 | -7.8971E-08 | 0 |
| 17 | 0 | 0.00037484 | 3.0582E-06 | -1.0117E-07 | 5.3883E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 143.68 | mm | 0.575 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 18 to 21 |  | 17.75 | mm | 0.142 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 13 to 17 |  | -8.11 | mm | 0.0649 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 6 to 12 |  | -4.37 | mm | 0.035 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 1 to 5 |  | 12.13 | mm | 0.097 | printed | text or table, f4 or fG4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints that an image height of 8.8 is 83% of the largest one, with a tube lens
  of 180 mm.
