# Microscope objective, 14 elements, 1.8 mm, NA 1.65

- lens: US5659425A/example-1
- source: US5659425A
- example: Example 1
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Immersion microscope
objective". It has 14 elements with spherical surfaces only. The focal length is 1.8 mm, the
numerical aperture on the side of the specimen 1.65. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.94.
- Field: image heights up to 0.033.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.4872 | 2.54 | 1.80518 / 25.43 | element 1, patent surface 21 |
| 2 | -14.3617 | 3.0112 | 1.6445 / 40.82 | element 2, patent surface 20 |
| 3 | 2.6403 | 1.3 | air | patent surface 19 |
| 4 | -6.8433 | 2.6848 | 1.6134 / 43.84 | element 3, patent surface 18 |
| 5 | 13.9811 | 4.9 | 1.43875 / 94.97 | element 4, patent surface 17 |
| 6 | -8.1214 | 0.2334 | air | patent surface 16 |
| 7 | 28.4328 | 1.2 | 1.6445 / 40.82 | element 5, patent surface 15 |
| 8 | 6.1286 | 5.4 | 1.43875 / 94.97 | element 6, patent surface 14 |
| 9 | -5.6171 | 1 | air | patent surface 13 |
| 10 | -5.2036 | 1.25 | 1.74 / 31.71 | element 7, patent surface 12 |
| 11 | 20.6259 | 4.8 | 1.618 / 63.38 | element 8, patent surface 11 |
| 12 | -8.0162 | 0.2 | air | patent surface 10 |
| 13 | 9.0192 | 7.3 | 1.43875 / 94.97 | element 9, patent surface 9 |
| 14 | -10.1935 | 1.2 | 1.713 / 53.84 | element 10, patent surface 8 |
| 15 | 22.9089 | 5.32 | 1.43875 / 94.97 | element 11, patent surface 7 |
| 16 | -12.675 | 0.1997 | air | patent surface 6 |
| 17 | 5.8271 | 2.45 | 1.883 / 40.78 | element 12, patent surface 5 |
| 18 | 10.9949 | 0.1325 | air | patent surface 4 |
| 19 | 2.2093 | 2.17 | 1.883 / 40.78 | element 13, patent surface 3 |
| 20 | 3.4374 | 0.51 | 1.7865 / 50 | element 14, patent surface 2 |
| 21 | infinity | 0.1289 | 1.78035 / 19.07 | patent surface 1, immersion oil |
| 22 | infinity | 0.17 | 1.7865 / 50 | cover glass, to the specimen |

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
- Field: the plots of the patent are labelled up to an image height of 3.3, at a magnification of
  100, and the light is traced backwards here.
