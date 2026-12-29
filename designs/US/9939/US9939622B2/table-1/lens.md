# Microscope system, 24 elements, 7.28 mm, NA 1.35

- lens: US9939622B2/table-1
- source: US9939622B2
- example: Table 1
- type: microscope system
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.28
- numerical_aperture: 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A microscope system by OLYMPUS CORPORATION from the patent "Microscope optical system". It has 24
elements with spherical surfaces only. The focal length is 7.28 mm, the numerical aperture on the
side of the specimen 1.35. The printed magnification is 10.6. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 19.656.
- Field: image heights up to 0.75.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.949 | 1 | 1.80106 / 34.97 | element 1, patent surface 43 |
| 2 | 31.0485 | 16.2552 | 1.63779 / 42.41 | element 2, patent surface 42 |
| 3 | -21.2159 | 55.208 | air | patent surface 41 |
| 4 | -26.2943 | 11.4346 | 1.5691 / 71.3 | element 3, patent surface 40 |
| 5 | -111.1346 | 16.954 | 1.60566 / 43.7 | element 4, patent surface 39 |
| 6 | -33.0053 | 0.1 | air | patent surface 38 |
| 7 | 37.0228 | 6.114 | 1.88306 / 40.76 | element 5, patent surface 37 |
| 8 | 141.6531 | 0.21 | air | patent surface 36 |
| 9 | 26.0988 | 4.5093 | 1.63779 / 42.41 | element 6, patent surface 35 |
| 10 | 61.8322 | 2.724 | 1.5691 / 71.3 | element 7, patent surface 34 |
| 11 | 16.5391 | 6.963 | air | patent surface 33 |
| 12 | -44.6574 | 1.026 | 1.88306 / 40.76 | element 8, patent surface 32 |
| 13 | 38.4122 | 9.337 | air | patent surface 31 |
| 14 | -13.075 | 2.782 | 1.63779 / 42.41 | element 9, patent surface 30 |
| 15 | -65.3505 | 12.12 | 1.49702 / 81.54 | element 10, patent surface 29 |
| 16 | -20.2826 | 0.1 | air | patent surface 28 |
| 17 | -158.1978 | 9.72 | 1.43876 / 94.93 | element 11, patent surface 27 |
| 18 | -29.1973 | 2 | 1.63779 / 42.41 | element 12, patent surface 26 |
| 19 | -63.4796 | 0.1 | air | patent surface 25 |
| 20 | 251.4964 | 17.085 | 1.43876 / 94.93 | element 13, patent surface 24 |
| 21 | -32.4026 | 2 | 1.75504 / 52.32 | element 14, patent surface 23 |
| 22 | -54.4885 | 0.1 | air | patent surface 22 |
| 23 | 120.1836 | 17.967 | 1.43876 / 94.93 | element 15, patent surface 21 |
| 24 | -47.4192 | 2 | 1.63779 / 42.41 | element 16, patent surface 20 |
| 25 | -98.5222 | 0.1 | air | patent surface 19 |
| 26 | 51.8791 | 16.552 | 1.43876 / 94.93 | element 17, patent surface 18 |
| 27 | -159.0457 | 2.1 | 1.63779 / 42.41 | element 18, patent surface 17 |
| 28 | 39.4561 | 14.718 | 1.43876 / 94.93 | element 19, patent surface 16 |
| 29 | -8064.5161 | 0.1 | air | patent surface 15 |
| 30 | 1368.5507 | 4.569 | 1.84676 / 23.78 | element 20, patent surface 14 |
| 31 | -202.3513 | 0.1 | air | patent surface 13 |
| 32 | infinity | 2 | 1.52289 / 59.9 | patent surface 12 |
| 33 | infinity | 0.1 | air | patent surface 11 |
| 34 | 39.8121 | 5.587 | 1.5691 / 71.3 | element 21, patent surface 10 |
| 35 | 52.4882 | 0.1 | air | patent surface 9 |
| 36 | 25.7359 | 22.751 | 1.5691 / 71.3 | element 22, patent surface 8 |
| 37 | 41.0219 | 0.163 | air | patent surface 7 |
| 38 | 11.6703 | 11.303 | 1.88306 / 40.76 | element 23, patent surface 6 |
| 39 | 6.1742 | 0.732 | 1.51635 / 64.14 | element 24, patent surface 5 |
| 40 | infinity | 0.5 | 1.51486 / 41 | patent surface 4 |
| 41 | infinity | 0.17 | 1.52347 / 54.45 | patent surface 3 |
| 42 | infinity | -0.68655 | air | patent surface 2, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.28 | mm | 0.0291 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 26 to 39 |  | 21.428 | mm | 0.171 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 4 to 25 |  | 197.413 | mm | 1.58 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 3 |  | -823.689 | mm | 6.59 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 10.6: not compared, only the focal length is.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.35 gives an RMS wavefront error of 0.009
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 7.95 and a magnification of 10.6, and the light is
  traced backwards here.
