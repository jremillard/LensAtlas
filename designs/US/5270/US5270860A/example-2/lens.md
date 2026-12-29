# Microscope objective, 15 elements, 4.5 mm, NA 0.93

- lens: US5270860A/example-2
- source: US5270860A
- example: Example 2
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.93
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective for microscopes". It
has 15 elements with spherical surfaces only. The focal length is 4.5 mm, the numerical aperture on
the side of the specimen 0.93. A correction collar moves lenses inside the objective to suit the
thickness of the cover glass. The table gives 3 settings.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: image heights up to 0.3312.
- Image plane: the last thickness is calculated, the paraxial focus at position 1. It is the focus
  in air, without a cover glass, which the table does not have.

| position | focal length | cover glass | working distance | d5 | d8 |
|---|---|---|---|---|---|
| 1 | 4.5 | 0.17 | 0.21 | 0.886 | 1.039 |
| 2 | not given | 0.11 | 0.25 | 1.325 | 0.6 |
| 3 | not given | 0.23 | 0.17 | 0.38 | 1.545 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass
and the working distance are printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.2181 | 2.1 | 1.80518 / 25.43 | element 1, patent surface 24 |
| 2 | 7.4999 | 1.3 | air | patent surface 23 |
| 3 | 25.3511 | 1.2 | 1.6134 / 43.84 | element 2, patent surface 22 |
| 4 | 4.5931 | 3.5 | air | patent surface 21 |
| 5 | -5.0966 | 1 | 1.50847 / 60.83 | element 3, patent surface 20 |
| 6 | -74.9219 | 3.6071 | 1.56907 / 71.3 | element 4, patent surface 19 |
| 7 | -7.5255 | 0.3 | air | patent surface 18 |
| 8 | -155.5193 | 1.2 | 1.5213 / 52.55 | element 5, patent surface 17 |
| 9 | 11.2928 | 6.95 | 1.43875 / 94.97 | element 6, patent surface 16 |
| 10 | -9.8594 | 1.2 | 1.6134 / 43.84 | element 7, patent surface 15 |
| 11 | -24.963 | 0.2 | air | patent surface 14 |
| 12 | 20.8386 | 3.3 | 1.43875 / 94.97 | element 8, patent surface 13 |
| 13 | -45.2966 | 0.2 | air | patent surface 12 |
| 14 | 12.2118 | 6.9 | 1.56907 / 71.3 | element 9, patent surface 11 |
| 15 | -12.8471 | 1 | 1.6134 / 43.84 | element 10, patent surface 10 |
| 16 | -182.5902 | d8 | air | patent surface 9 |
| 17 | 71.9786 | 3 | 1.43875 / 94.97 | element 11, patent surface 8 |
| 18 | -10.8819 | 1 | 1.6134 / 43.84 | element 12, patent surface 7 |
| 19 | -70.1918 | d5 | air | patent surface 6 |
| 20 | 62.2689 | 1 | 1.61659 / 36.63 | element 13, patent surface 5 |
| 21 | 11.8475 | 2.2 | 1.43875 / 94.97 | element 14, patent surface 4 |
| 22 | -322.6537 | 0.1 | air | patent surface 3 |
| 23 | 2.9979 | 3.7913 | 1.7865 / 50 | element 15, patent surface 2 |
| 24 | 3.1143 | 0.32184 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | text before the table: f = 4.5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 1, the setting for the usual glass.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  40, and the light is traced backwards here.
