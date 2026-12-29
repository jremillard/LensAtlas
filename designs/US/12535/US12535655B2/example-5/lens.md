# Microscope objective, 14 elements, 179.66 mm, NA 0.03

- lens: US12535655B2/example-5
- source: US12535655B2
- example: Example 5
- type: microscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.66
- numerical_aperture: 0.03
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Microscope objective". It has 14
elements and 4 aspheric surfaces. The focal length is 179.66 mm, the numerical aperture on the side
of the specimen 0.03.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.78.
- Field: image heights up to 13.2.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.504 | 4.12 | 1.43985 / 94.93 | element 1, patent surface 24 |
| 2 | -174.307 | 0.45 | air | patent surface 23 |
| 3 | 8.276 | 3.72 | 1.43985 / 94.93 | element 2, patent surface 22 |
| 4 | -9.191 | 0.7 | 1.88815 / 40.76 | element 3, patent surface 21 |
| 5 | 27.255 | 3.36 | air | patent surface 20 |
| 6 | -7.556 | 0.7 | 1.88815 / 40.76 | element 4, patent surface 19 |
| 7 | 6.695 | 1.75 | 1.67765 / 32.1 | element 5, patent surface 18 |
| 8 | -5.255 | 0.21 | air | patent surface 17 |
| 9 | 540.694 | 1.71 | 1.69417 / 31.07 | element 6, patent surface 16 |
| 10 | -3.1 | 0.7 | 1.88815 / 40.76 | element 7, patent surface 15 |
| 11 | 2.857 | 2.08 | 1.59667 / 35.31 | element 8, patent surface 14 |
| 12 | -29.244 | 1.2 | air | patent surface 13 |
| 13 | 16.342 | 1 | 1.48915 / 70.23 | element 9, asphere, patent surface 12 |
| 14 | 5.244 | 0.23 | air | asphere, patent surface 11 |
| 15 | 20 | 2.19 | 1.59911 / 39.24 | element 10, patent surface 10 |
| 16 | -3.119 | 0.7 | 1.88815 / 40.76 | element 11, patent surface 9 |
| 17 | 10.511 | 0.98 | 1.57829 / 41.5 | element 12, patent surface 8 |
| 18 | 3193.244 | 12.32 | air | patent surface 7 |
| 19 | -34.38 | 3.1 | 1.51977 / 52.43 | element 13, asphere, patent surface 6 |
| 20 | -18.182 | 0.2 | air | asphere, patent surface 5 |
| 21 | -83.9 | 4.62 | 1.88815 / 40.76 | element 14, patent surface 4 |
| 22 | -22 | 3 | air | patent surface 3 |
| 23 | infinity | 0.17 | 1.52321 / 56.02 | patent surface 2 |
| 24 | infinity | 3.20678 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.9142 | -0.008632 | 0.001054 | 0 | 0 |
| 14 | -10 | -0.0055712 | 0.00028766 | 0 | 0 |
| 19 | -4.0935 | 0.00010362 | -2.8212E-07 | 0 | 0 |
| 20 | 0.5413 | 8.2327E-05 | 2.1913E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 179.66 | mm | 0.719 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 19 to 22 |  | 22.41 | mm | 0.179 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 13 to 18 |  | -6.25 | mm | 0.05 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 6 to 12 |  | -6.13 | mm | 0.049 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 1 to 5 |  | 16.47 | mm | 0.132 | printed | text or table, f4 or fG4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints that an image height of 10.6 is 80% of the largest one, with a tube lens
  of 180 mm.
