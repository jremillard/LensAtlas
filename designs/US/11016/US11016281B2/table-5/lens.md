# Microscope system, 19 elements, NA 1.41

- lens: US11016281B2/table-5
- source: US11016281B2
- example: Table 5
- type: microscope system
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 1.41
- magnification: 0.0166667
- wavelength_um: 0.5461
- reading: program

## Description

A microscope system by OLYMPUS CORPORATION from the patent "Imaging optical system and microscope
system". It has 19 elements with spherical surfaces only. The table has the whole system from the
specimen to the image. The printed magnification is 60. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at a distance of 156.927 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 1.41 on the side of the specimen. No expected value depends on it.
- Field: object heights up to 11.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.03 | 1.64825 / 40.82 | element 1, patent surface 31 |
| 2 | 50.71 | 6.024 | 1.83932 / 37.17 | element 2, patent surface 30 |
| 3 | -84.3099 | 0.697 | air | patent surface 29 |
| 4 | 102.8477 | 3.474 | 1.81077 / 40.95 | element 3, patent surface 28 |
| 5 | 37.5679 | 7.732 | 1.48915 / 70.21 | element 4, patent surface 27 |
| 6 | -68.7541 | 119 | air | patent surface 26 |
| 7 | 7.7872 | 4.056 | 1.74341 / 32.26 | element 5, patent surface 25 |
| 8 | 160.5239 | 2.0396 | air | patent surface 24 |
| 9 | -15.9215 | 0.5 | 1.77621 / 49.6 | element 6, patent surface 23 |
| 10 | 4.4975 | 2.7792 | air | patent surface 22 |
| 11 | -3.3871 | 3.016 | 1.83945 / 42.73 | element 7, patent surface 21 |
| 12 | -21.2446 | 3.339 | 1.57098 / 71.3 | element 8, patent surface 20 |
| 13 | -6.2225 | 0.15 | air | patent surface 19 |
| 14 | -96.6908 | 2.165 | 1.57098 / 71.3 | element 9, patent surface 18 |
| 15 | -11.8705 | 0.15 | air | patent surface 17 |
| 16 | 71.7589 | 0.5 | 1.61664 / 44.49 | element 10, patent surface 16 |
| 17 | 7.4439 | 7.02 | 1.43986 / 94.66 | element 11, patent surface 15 |
| 18 | -8.9209 | 0.5 | 1.64132 / 42.41 | element 12, patent surface 14 |
| 19 | -38.1374 | 0.15 | air | patent surface 13 |
| 20 | 12.8588 | 5.162 | 1.43986 / 94.66 | element 13, patent surface 12 |
| 21 | -16.5897 | 0.5 | 1.64132 / 42.41 | element 14, patent surface 11 |
| 22 | 11.9163 | 5.046 | 1.43986 / 94.66 | element 15, patent surface 10 |
| 23 | -31.1937 | 0.15 | air | patent surface 9 |
| 24 | 25.3193 | 3.895 | 1.43986 / 94.66 | element 16, patent surface 8 |
| 25 | -18.406 | 0.15 | air | patent surface 7 |
| 26 | 14.9285 | 1.963 | 1.57098 / 71.3 | element 17, patent surface 6 |
| 27 | 78.3319 | 0.15 | air | patent surface 5 |
| 28 | 4.1166 | 5.348 | 1.83945 / 42.73 | element 18, patent surface 4 |
| 29 | 1.319 | 0.54 | 1.51825 / 64.14 | element 19, patent surface 3 |
| 30 | infinity | 0.18 | 1.51793 / 41 | patent surface 2 |
| 31 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 32 | infinity | 0.0001 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 0.0166667 |  | 8.33e-05 | printed | text next to the table, β = 60 from the specimen to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent plots coma at 0.6 of the image height, which is 6.60 mm, so the image height is 11 mm.
  It is the object here, because the light goes the other way.
