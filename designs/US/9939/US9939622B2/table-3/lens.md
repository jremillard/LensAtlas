# Microscope system, 23 elements, 5.7 mm, NA 1.1

- lens: US9939622B2/table-3
- source: US9939622B2
- example: Table 3
- type: microscope system
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- numerical_aperture: 1.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope system by OLYMPUS CORPORATION from the patent "Microscope optical system". It has 23
elements with spherical surfaces only. The focal length is 5.7 mm, the numerical aperture on the
side of the specimen 1.1. The printed magnification is 10.6. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The focal length of a lens group that ends inside glass is 1 / power, as in the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.54.
- Field: image heights up to 0.75.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.2158 | 1.8218 | 1.80106 / 34.97 | element 1, patent surface 42 |
| 2 | -17.5946 | 0.8 | 1.63779 / 42.41 | element 2, patent surface 41 |
| 3 | 19.0111 | 6.6958 | air | patent surface 40 |
| 4 | -17.0454 | 7.43 | 1.5691 / 71.3 | element 3, patent surface 39 |
| 5 | 48.7177 | 9.5728 | 1.71303 / 53.87 | element 4, patent surface 38 |
| 6 | -29.6073 | 0.6 | air | patent surface 37 |
| 7 | 121.8691 | 3.525 | 1.88306 / 40.76 | element 5, patent surface 36 |
| 8 | -54.2902 | 11.22 | air | patent surface 35 |
| 9 | -34.3345 | 0.8 | 1.43876 / 94.93 | element 6, patent surface 34 |
| 10 | 132.8169 | 29.556 | air | patent surface 33 |
| 11 | 95.6489 | 0.8 | 1.49702 / 81.54 | element 7, patent surface 32 |
| 12 | 31.9133 | 12.712 | air | patent surface 31 |
| 13 | -21.5497 | 1.77 | 1.63779 / 42.41 | element 8, patent surface 30 |
| 14 | -388.5025 | 4.821 | 1.49702 / 81.54 | element 9, patent surface 29 |
| 15 | -36.2738 | 0.494 | air | patent surface 28 |
| 16 | -219.9035 | 20.083 | 1.43876 / 94.93 | element 10, patent surface 27 |
| 17 | -24.7353 | 2 | 1.63779 / 42.41 | element 11, patent surface 26 |
| 18 | -31.1155 | 0.1 | air | patent surface 25 |
| 19 | -826.8075 | 8.514 | 1.43876 / 94.93 | element 12, patent surface 24 |
| 20 | -39.6122 | 2 | 1.75504 / 52.32 | element 13, patent surface 23 |
| 21 | -107.0438 | 0.1 | air | patent surface 22 |
| 22 | 302.3318 | 11.5 | 1.43876 / 94.93 | element 14, patent surface 21 |
| 23 | -40.0262 | 2 | 1.75504 / 52.32 | element 15, patent surface 20 |
| 24 | -76.9804 | 0.1 | air | patent surface 19 |
| 25 | 67.8512 | 11.647 | 1.43876 / 94.93 | element 16, patent surface 18 |
| 26 | -86.0405 | 2 | 1.63779 / 42.41 | element 17, patent surface 17 |
| 27 | 59.2521 | 8.781 | 1.43876 / 94.93 | element 18, patent surface 16 |
| 28 | -332.2263 | 0.1 | air | patent surface 15 |
| 29 | 302.4966 | 4.365 | 1.67276 / 32.1 | element 19, patent surface 14 |
| 30 | -166.2986 | 0.1 | air | patent surface 13 |
| 31 | infinity | 2 | 1.52289 / 59.9 | patent surface 12 |
| 32 | infinity | 3.868 | air | patent surface 11 |
| 33 | 90.9917 | 9.7 | 1.5691 / 71.3 | element 20, patent surface 10 |
| 34 | -805.2777 | 0.842 | air | patent surface 9 |
| 35 | 29.4368 | 24.859 | 1.5691 / 71.3 | element 21, patent surface 8 |
| 36 | 35.5773 | 0.482 | air | patent surface 7 |
| 37 | 15.5683 | 14.311 | 1.88306 / 40.76 | element 22, patent surface 6 |
| 38 | 14.1824 | 1.076 | 1.51635 / 64.14 | element 23, patent surface 5 |
| 39 | infinity | 0.5 | 1.51486 / 41 | patent surface 4 |
| 40 | infinity | 0.17 | 1.52347 / 54.45 | patent surface 3 |
| 41 | infinity | -0.53797 | air | patent surface 2, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.0228 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 25 to 38 |  | 23.828 | mm | 0.191 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 11 to 24 |  | -666.667 | mm | 5.33 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 10 |  | -173.19 | mm | 1.39 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 10.6: not compared, only the focal length is.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.1 gives an RMS wavefront error of 0.008
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 7.95 and a magnification of 10.6, and the light is
  traced backwards here.
