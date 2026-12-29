# Microscope system, 14 elements, NA 0.8

- lens: US11016281B2/table-2
- source: US11016281B2
- example: Table 2
- type: microscope system
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.8
- magnification: 0.05
- wavelength_um: 0.5461
- reading: program

## Description

A microscope system by OLYMPUS CORPORATION from the patent "Imaging optical system and microscope
system". It has 14 elements with spherical surfaces only. The table has the whole system from the
specimen to the image. The printed magnification is 20.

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
- Aperture: numerical aperture 0.8 on the side of the specimen. No expected value depends on it.
- Field: object heights up to 11.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.03 | 1.64825 / 40.82 | element 1, patent surface 24 |
| 2 | 50.71 | 6.024 | 1.83932 / 37.17 | element 2, patent surface 23 |
| 3 | -84.3099 | 0.697 | air | patent surface 22 |
| 4 | 102.8477 | 3.474 | 1.81077 / 40.95 | element 3, patent surface 21 |
| 5 | 37.5679 | 7.732 | 1.48915 / 70.21 | element 4, patent surface 20 |
| 6 | -68.7541 | 119 | air | patent surface 19 |
| 7 | 11.4968 | 3.049 | 1.74341 / 32.26 | element 5, patent surface 18 |
| 8 | 20.9997 | 0.731 | air | patent surface 17 |
| 9 | 10.7265 | 2.646 | 1.74435 / 52.64 | element 6, patent surface 16 |
| 10 | 6.3912 | 5 | air | patent surface 15 |
| 11 | -8.2723 | 1.5 | 1.64132 / 42.41 | element 7, patent surface 14 |
| 12 | 18.5 | 4.943 | 1.43986 / 94.66 | element 8, patent surface 13 |
| 13 | -10.8229 | 0.497 | air | patent surface 12 |
| 14 | 15.1109 | 5.289 | 1.43986 / 94.66 | element 9, patent surface 11 |
| 15 | -12.5928 | 1.5 | 1.64132 / 42.41 | element 10, patent surface 10 |
| 16 | 13.3079 | 7.051 | 1.43986 / 94.66 | element 11, patent surface 9 |
| 17 | -18.2379 | 2.218 | air | patent surface 8 |
| 18 | 18.1688 | 3.701 | 1.43986 / 94.66 | element 12, patent surface 7 |
| 19 | -30.0778 | 0.296 | air | patent surface 6 |
| 20 | 7.3726 | 3.921 | 1.43986 / 94.66 | element 13, patent surface 5 |
| 21 | 8.3753 | 0.278 | air | patent surface 4 |
| 22 | 5.5638 | 5.316 | 1.77621 / 49.6 | element 14, patent surface 3 |
| 23 | 4.0367 | 1.22 | air | patent surface 2 |
| 24 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 25 | infinity | -0.00049 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 0.05 |  | 0.00025 | printed | text next to the table, β = 20 from the specimen to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.8 gives an RMS wavefront error of 0.020
  waves on the axis. This is a check of the reading, not a printed value.
- The patent plots coma at 0.6 of the image height, which is 6.60 mm, so the image height is 11 mm.
  It is the object here, because the light goes the other way.
