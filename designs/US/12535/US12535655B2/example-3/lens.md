# Microscope objective, 12 elements, 143.45 mm, NA 0.04

- lens: US12535655B2/example-3
- source: US12535655B2
- example: Example 3
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 143.45
- numerical_aperture: 0.04
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Microscope objective". It has 12
elements and 3 aspheric surfaces. The focal length is 143.45 mm, the numerical aperture on the side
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.476.
- Field: image heights up to 8.448.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.34 | 4 | 1.43985 / 94.93 | element 1, patent surface 21 |
| 2 | -26.569 | 1.2 | 1.8976 / 37.13 | element 2, patent surface 20 |
| 3 | 53.885 | 0.2 | air | patent surface 19 |
| 4 | 8.621 | 3.35 | 1.58547 / 59.38 | element 3, asphere, patent surface 18 |
| 5 | -33.797 | 2.8 | air | asphere, patent surface 17 |
| 6 | -18.609 | 0.8 | 1.88815 / 40.76 | element 4, patent surface 16 |
| 7 | 4.75 | 3.2 | 1.59667 / 35.31 | element 5, patent surface 15 |
| 8 | -8.398 | 0.2 | air | patent surface 14 |
| 9 | -14.755 | 0.7 | 1.88815 / 40.76 | element 6, patent surface 13 |
| 10 | 3.963 | 3.7 | 1.67765 / 32.1 | element 7, patent surface 12 |
| 11 | -3.684 | 0.7 | 1.88815 / 40.76 | element 8, patent surface 11 |
| 12 | -488.869 | 7.81 | air | patent surface 10 |
| 13 | -19.587 | 1.1 | 1.83945 / 42.74 | element 9, patent surface 9 |
| 14 | 8.144 | 1.74 | 1.69473 / 31.02 | element 10, patent surface 8 |
| 15 | 16.17 | 7.01 | air | asphere, patent surface 7 |
| 16 | -60.759 | 4.1 | 1.49846 / 81.54 | element 11, patent surface 6 |
| 17 | -13.858 | 0.2 | air | patent surface 5 |
| 18 | -33.534 | 3.3 | 1.82017 / 46.62 | element 12, patent surface 4 |
| 19 | -16.243 | 3.1 | air | patent surface 3 |
| 20 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 21 | infinity | 0.42585 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.8685E-05 | -3.7086E-07 | 8.1766E-10 | 0 |
| 5 | 0 | 0.00018132 | -8.5952E-07 | 3.0572E-09 | 0 |
| 15 | 0 | -1.4826E-05 | 1.7563E-06 | -1.2432E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 143.45 | mm | 0.574 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 16 to 19 |  | 18.28 | mm | 0.146 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 13 to 15 |  | -9.27 | mm | 0.0742 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 6 to 12 |  | -3.91 | mm | 0.0313 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 1 to 5 |  | 11.46 | mm | 0.0917 | printed | text or table, f4 or fG4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints that an image height of 8.8 is 83% of the largest one, with a tube lens
  of 180 mm.
