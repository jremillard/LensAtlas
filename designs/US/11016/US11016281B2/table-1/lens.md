# Microscope system, 12 elements, NA 0.16

- lens: US11016281B2/table-1
- source: US11016281B2
- example: Table 1
- type: microscope system
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.16
- magnification: 0.25
- wavelength_um: 0.5461
- reading: program

## Description

A microscope system by OLYMPUS CORPORATION from the patent "Imaging optical system and microscope
system". It has 12 elements with spherical surfaces only. The table has the whole system from the
specimen to the image. The printed magnification is 4.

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
- Aperture: numerical aperture 0.16 on the side of the specimen. No expected value depends on it.
- Field: object heights up to 13.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.03 | 1.64825 / 40.82 | element 1, patent surface 20 |
| 2 | 50.71 | 6.024 | 1.83932 / 37.17 | element 2, patent surface 19 |
| 3 | -84.3099 | 0.697 | air | patent surface 18 |
| 4 | 102.8477 | 3.474 | 1.81077 / 40.95 | element 3, patent surface 17 |
| 5 | 37.5679 | 7.732 | 1.48915 / 70.21 | element 4, patent surface 16 |
| 6 | -68.7541 | 119 | air | patent surface 15 |
| 7 | 14.0427 | 3.57 | 1.49846 / 81.54 | element 5, patent surface 14 |
| 8 | -185.9612 | 0.301 | air | patent surface 13 |
| 9 | 18.1858 | 3.897 | 1.43986 / 94.66 | element 6, patent surface 12 |
| 10 | -20.4365 | 1.561 | 1.48915 / 70.23 | element 7, patent surface 11 |
| 11 | 20.1257 | 0.471 | air | patent surface 10 |
| 12 | 8.5226 | 2.977 | 1.43986 / 94.66 | element 8, patent surface 9 |
| 13 | -36.266 | 2.523 | 1.75844 / 52.32 | element 9, patent surface 8 |
| 14 | 5.7177 | 2.746 | air | patent surface 7 |
| 15 | -7.3477 | 1.733 | 1.51825 / 64.14 | element 10, patent surface 6 |
| 16 | 10.1728 | 3.09 | 1.43986 / 94.66 | element 11, patent surface 5 |
| 17 | -9.8755 | 8.021 | air | patent surface 4 |
| 18 | 22.1977 | 3.268 | 1.51825 / 64.14 | element 12, patent surface 3 |
| 19 | -20.4097 | 13.244 | air | patent surface 2 |
| 20 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 21 | infinity | 0.01322 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 0.25 |  | 0.00125 | printed | text next to the table, β = 4 from the specimen to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.16 gives an RMS wavefront error of 0.007
  waves on the axis. This is a check of the reading, not a printed value.
- The patent plots coma at 0.6 of the image height, which is 7.80 mm, so the image height is 13 mm.
  It is the object here, because the light goes the other way.
