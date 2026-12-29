# Microscope objective, 12 elements, 143.46 mm, NA 0.037

- lens: US12535655B2/example-4
- source: US12535655B2
- example: Example 4
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 143.46
- numerical_aperture: 0.037
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Microscope objective". It has 12
elements and 2 aspheric surfaces. The focal length is 143.46 mm, the numerical aperture on the side
of the specimen 0.037.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.616.
- Field: image heights up to 8.448.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.477 | 3.35 | 1.43985 / 94.93 | element 1, patent surface 20 |
| 2 | -18.24 | 0.6 | 1.85902 / 40.38 | element 2, patent surface 19 |
| 3 | -92.668 | 0.2 | air | asphere, patent surface 18 |
| 4 | 8.832 | 2.8 | 1.53006 / 76.46 | element 3, patent surface 17 |
| 5 | -61.103 | 3.35 | air | patent surface 16 |
| 6 | -18.197 | 0.71 | 1.88815 / 40.76 | element 4, patent surface 15 |
| 7 | 4.76 | 2.45 | 1.59667 / 35.31 | element 5, patent surface 14 |
| 8 | -9.595 | 0.77 | air | patent surface 13 |
| 9 | -15.158 | 0.63 | 1.88815 / 40.76 | element 6, patent surface 12 |
| 10 | 4.066 | 3 | 1.67765 / 32.1 | element 7, patent surface 11 |
| 11 | -4.087 | 0.65 | 1.88815 / 40.76 | element 8, patent surface 10 |
| 12 | 26.063 | 8.76 | air | patent surface 9 |
| 13 | -15.335 | 1.9 | 1.70442 / 30.13 | element 9, patent surface 8 |
| 14 | -7.129 | 1.01 | 1.91137 / 35.04 | element 10, patent surface 7 |
| 15 | 10.237 | 4.24 | 1.69473 / 31.02 | element 11, patent surface 6 |
| 16 | -23.675 | 6.41 | air | asphere, patent surface 5 |
| 17 | -54.391 | 5.26 | 1.82017 / 46.62 | element 12, patent surface 4 |
| 18 | -14.565 | 3.1 | air | patent surface 3 |
| 19 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 20 | infinity | 0.31285 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.7104E-05 | 6.4543E-08 | 2.3992E-09 | 0 |
| 16 | 0 | 5.2267E-05 | 1.4478E-06 | -1.2305E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 143.46 | mm | 0.574 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 17 to 18 |  | 22.89 | mm | 0.183 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 13 to 16 |  | -16.61 | mm | 0.133 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 6 to 12 |  | -3.22 | mm | 0.0258 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 1 to 5 |  | 11.19 | mm | 0.0895 | printed | text or table, f4 or fG4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints that an image height of 8.8 is 83% of the largest one, with a tube lens
  of 180 mm.
