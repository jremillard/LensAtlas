# Microscope objective, 13 elements, 1.8 mm, NA 1.25

- lens: US5659425A/example-3
- source: US5659425A
- example: Example 3
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Immersion microscope
objective". It has 13 elements with spherical surfaces only. The focal length is 1.8 mm, the
numerical aperture on the side of the specimen 1.25. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.5.
- Field: image heights up to 0.1326.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.373 | 3.6566 | 1.63636 / 35.37 | element 1, patent surface 20 |
| 2 | -13.3645 | 2.1182 | 1.50378 / 66.81 | element 2, patent surface 19 |
| 3 | 3.7102 | 6.3491 | air | patent surface 18 |
| 4 | -3.6004 | 7.0984 | 1.52944 / 51.72 | element 3, patent surface 17 |
| 5 | 10.9329 | 5.5793 | 1.43875 / 94.97 | element 4, patent surface 16 |
| 6 | -6.6682 | 0.3 | air | patent surface 15 |
| 7 | 28.1461 | 0.9 | 1.6445 / 40.82 | element 5, patent surface 14 |
| 8 | 7.7983 | 4.0024 | 1.43875 / 94.97 | element 6, patent surface 13 |
| 9 | -9.7321 | 1.5962 | air | patent surface 12 |
| 10 | -5.3372 | 1.0954 | 1.6445 / 40.82 | element 7, patent surface 11 |
| 11 | 69.6153 | 5.0826 | 1.43875 / 94.97 | element 8, patent surface 10 |
| 12 | -7.0602 | 0.2 | air | patent surface 9 |
| 13 | 10.0289 | 5.3 | 1.43875 / 94.97 | element 9, patent surface 8 |
| 14 | -10.1905 | 1 | 1.7865 / 50 | element 10, patent surface 7 |
| 15 | -26.133 | 0.1999 | air | patent surface 6 |
| 16 | 7.3492 | 3.1452 | 1.56907 / 71.3 | element 11, patent surface 5 |
| 17 | 107.1427 | 0.1992 | air | patent surface 4 |
| 18 | 2.9864 | 3.4356 | 1.7865 / 50 | element 12, patent surface 3 |
| 19 | 0.736 | 0.43 | 1.51633 / 64.15 | element 13, patent surface 2 |
| 20 | infinity | 0.1329 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 21 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | text before the tables: focal length f=1.8 |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 13.26, at a magnification of
  100, and the light is traced backwards here.
