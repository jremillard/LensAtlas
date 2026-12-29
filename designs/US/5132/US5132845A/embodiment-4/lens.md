# Microscope objective, 19 elements, 0.72 mm, NA 0.9

- lens: US5132845A/embodiment-4
- source: US5132845A
- example: Embodiment 4
- type: microscope objective
- elements: 19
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
lens system". It has 19 elements with spherical surfaces only. The focal length is 0.72 mm, the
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
| 1 | -5.0651 | 1 | 1.74 / 31.71 | element 1, patent surface 28 |
| 2 | 2.3533 | 2.2 | 1.56907 / 71.3 | element 2, patent surface 27 |
| 3 | -2.7556 | 0.1479 | air | patent surface 26 |
| 4 | 56.0085 | 0.8 | 1.883 / 40.78 | element 3, patent surface 25 |
| 5 | 2.5497 | 1.9 | air | patent surface 24 |
| 6 | 9.1457 | 1.8 | 1.80518 / 25.43 | element 4, patent surface 23 |
| 7 | -4.0858 | 0.7 | 1.6779 / 55.33 | element 5, patent surface 22 |
| 8 | 3.2786 | 2.1 | 1.80518 / 25.43 | element 6, patent surface 21 |
| 9 | 100.7177 | 1.4773 | air | patent surface 20 |
| 10 | 15.8567 | 1.0621 | 1.6134 / 43.84 | element 7, patent surface 19 |
| 11 | 5.2419 | 1.3977 | air | patent surface 18 |
| 12 | -9.1286 | 0.9 | 1.6134 / 43.84 | element 8, patent surface 17 |
| 13 | 4.7566 | 4.9 | 1.43875 / 94.97 | element 9, patent surface 16 |
| 14 | -3.3142 | 1 | 1.74 / 31.71 | element 10, patent surface 15 |
| 15 | -6.0131 | 0.1893 | air | patent surface 14 |
| 16 | 100.4672 | 3.6 | 1.56907 / 71.3 | element 11, patent surface 13 |
| 17 | -5.6572 | 1 | 1.6134 / 43.84 | element 12, patent surface 12 |
| 18 | 63.6114 | 3.1 | 1.56907 / 71.3 | element 13, patent surface 11 |
| 19 | -11.6822 | 0.1 | air | patent surface 10 |
| 20 | 14.0673 | 2.4 | 1.56907 / 71.3 | element 14, patent surface 9 |
| 21 | 73.9886 | 1 | 1.6134 / 43.84 | element 15, patent surface 8 |
| 22 | 6.1745 | 4.7 | 1.43875 / 94.97 | element 16, patent surface 7 |
| 23 | -25.8366 | 0.2 | air | patent surface 6 |
| 24 | 7.2177 | 4.5 | 1.618 / 63.38 | element 17, patent surface 5 |
| 25 | -6.859 | 0.7 | 1.6134 / 43.84 | element 18, patent surface 4 |
| 26 | 155.906 | 0.1 | air | patent surface 3 |
| 27 | 2.346 | 1.77 | 1.6779 / 55.33 | element 19, patent surface 2 |
| 28 | 3.2257 | 1.2558 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.72 | mm | 0.0051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.2558 | mm | 0.00502 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.005
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  250, and the light is traced backwards here.
