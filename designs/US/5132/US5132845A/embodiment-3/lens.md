# Microscope objective, 20 elements, 0.72 mm, NA 0.9

- lens: US5132845A/embodiment-3
- source: US5132845A
- example: Embodiment 3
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
| 1 | -26.2158 | 1 | 1.74 / 31.71 | element 1, patent surface 30 |
| 2 | 1.8357 | 2.2 | 1.56907 / 71.3 | element 2, patent surface 29 |
| 3 | -2.8023 | 0.2 | air | patent surface 28 |
| 4 | -9.5193 | 0.8 | 1.883 / 40.78 | element 3, patent surface 27 |
| 5 | 2.7181 | 2.0347 | air | patent surface 26 |
| 6 | 93.2491 | 1.8 | 1.80518 / 25.43 | element 4, patent surface 25 |
| 7 | -3.3446 | 0.7 | 1.6779 / 55.33 | element 5, patent surface 24 |
| 8 | 3.5099 | 2 | 1.80518 / 25.43 | element 6, patent surface 23 |
| 9 | -11.5789 | 1.3 | air | patent surface 22 |
| 10 | -3.6078 | 0.8 | 1.6134 / 43.84 | element 7, patent surface 21 |
| 11 | -9.7428 | 2.7 | 1.618 / 63.38 | element 8, patent surface 20 |
| 12 | -5.6648 | 0.9411 | air | patent surface 19 |
| 13 | 7.7316 | 0.9 | 1.6134 / 43.84 | element 9, patent surface 18 |
| 14 | 4.2571 | 1.3977 | air | patent surface 17 |
| 15 | -11.5932 | 0.9 | 1.74 / 31.71 | element 10, patent surface 16 |
| 16 | 9.7984 | 2.8 | 1.56907 / 71.3 | element 11, patent surface 15 |
| 17 | -9.7501 | 0.002 | air | patent surface 14 |
| 18 | 60.9076 | 3.6 | 1.56907 / 71.3 | element 12, patent surface 13 |
| 19 | -13.6144 | 1 | 1.7185 / 33.52 | element 13, patent surface 12 |
| 20 | infinity | 2.3 | 1.56907 / 71.3 | element 14, patent surface 11 |
| 21 | -11.4193 | 0.1 | air | patent surface 10 |
| 22 | 14.2077 | 3 | 1.56907 / 71.3 | element 15, patent surface 9 |
| 23 | -10.2836 | 1 | 1.6134 / 43.84 | element 16, patent surface 8 |
| 24 | 5.4308 | 4.4 | 1.43875 / 94.97 | element 17, patent surface 7 |
| 25 | -21.4182 | 0.05 | air | patent surface 6 |
| 26 | 8.2617 | 4.5 | 1.618 / 63.38 | element 18, patent surface 5 |
| 27 | -5.5305 | 0.7 | 1.6134 / 43.84 | element 19, patent surface 4 |
| 28 | -22.4188 | 0.1 | air | patent surface 3 |
| 29 | 2.6043 | 2.7 | 1.6779 / 55.33 | element 20, patent surface 2 |
| 30 | 3.2931 | 0.6744 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.72 | mm | 0.0051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.6744 | mm | 0.0027 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.005
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  250, and the light is traced backwards here.
