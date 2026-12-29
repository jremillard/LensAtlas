# Microscope objective, 20 elements, 0.72 mm, NA 0.9

- lens: US5132845A/lens-1
- source: US5132845A
- example: Lens table 1 of the patent
- type: microscope objective
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.72
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "High mangification objective
lens system". It has 20 elements with spherical surfaces only. The focal length is 0.72 mm, the
numerical aperture on the side of the specimen 0.9.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.296.
- Field: image heights up to 0.053.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.3291 | 0.7 | 1.6445 / 40.82 | element 1, patent surface 31 |
| 2 | 2.1497 | 1 | air | patent surface 30 |
| 3 | 10.1279 | 1 | 1.80518 / 25.43 | element 2, patent surface 29 |
| 4 | -3.6578 | 0.704 | air | patent surface 28 |
| 5 | -7.5044 | 0.9 | 1.74 / 31.71 | element 3, patent surface 27 |
| 6 | 1.8339 | 2.2 | 1.56907 / 71.3 | element 4, patent surface 26 |
| 7 | -2.3033 | 0.4263 | air | patent surface 25 |
| 8 | -3.9861 | 0.8 | 1.883 / 40.78 | element 5, patent surface 24 |
| 9 | 2.8945 | 1.7918 | air | patent surface 23 |
| 10 | 15.299 | 1.8 | 1.80518 / 25.43 | element 6, patent surface 22 |
| 11 | -6.9557 | 0.7 | 1.6516 / 58.52 | element 7, patent surface 21 |
| 12 | 7.2184 | 2.8591 | 1.80518 / 25.43 | element 8, patent surface 20 |
| 13 | -10.6528 | 1.7432 | air | patent surface 19 |
| 14 | 20.8852 | 0.9 | 1.74 / 31.71 | element 9, patent surface 18 |
| 15 | 7.6484 | 1.3977 | air | patent surface 17 |
| 16 | -12.4038 | 0.9 | 1.74 / 31.71 | element 10, patent surface 16 |
| 17 | 5.482 | 2.8 | 1.56907 / 71.3 | element 11, patent surface 15 |
| 18 | -8.7831 | 0.183 | air | patent surface 14 |
| 19 | 40.9012 | 3.6 | 1.56907 / 71.3 | element 12, patent surface 13 |
| 20 | -9.3151 | 1 | 1.7185 / 33.52 | element 13, patent surface 12 |
| 21 | -3508.1877 | 3.1093 | 1.56907 / 71.3 | element 14, patent surface 11 |
| 22 | -13.2265 | 0.3796 | air | patent surface 10 |
| 23 | 10.6993 | 2.706 | 1.56907 / 71.3 | element 15, patent surface 9 |
| 24 | 87.4608 | 1 | 1.6134 / 43.84 | element 16, patent surface 8 |
| 25 | 5.8684 | 4 | 1.43875 / 94.97 | element 17, patent surface 7 |
| 26 | -23.6186 | 0.1 | air | patent surface 6 |
| 27 | 7.5497 | 4.5 | 1.618 / 63.38 | element 18, patent surface 5 |
| 28 | -5.7609 | 0.7 | 1.6134 / 43.84 | element 19, patent surface 4 |
| 29 | -78.3681 | 0.1 | air | patent surface 3 |
| 30 | 1.9814 | 1.6 | 1.6779 / 55.33 | element 20, patent surface 2 |
| 31 | 2.7308 | 0.9 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.72 | mm | 0.0051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.9 | mm | 0.051 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.003
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  250, and the light is traced backwards here.
