# Microscope objective, 13 elements, 4.5 mm, NA 0.93

- lens: US5270860A/example-1
- source: US5270860A
- example: Example 1
- type: microscope objective
- elements: 13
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
has 13 elements with spherical surfaces only. The focal length is 4.5 mm, the numerical aperture on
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

| position | focal length | cover glass | working distance | d2 | d5 |
|---|---|---|---|---|---|
| 1 | 4.5 | 0.17 | 0.21 | 1.105 | 1.132 |
| 2 | not given | 0.11 | 0.25 | 1.679 | 0.558 |
| 3 | not given | 0.23 | 0.17 | 0.38 | 1.857 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass
and the working distance are printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4048 | 2.1 | 1.80518 / 25.43 | element 1, patent surface 21 |
| 2 | 8.1822 | 1.3 | air | patent surface 20 |
| 3 | 38.7016 | 1.2 | 1.6134 / 43.84 | element 2, patent surface 19 |
| 4 | 4.8421 | 3.1711 | air | patent surface 18 |
| 5 | -5.1093 | 1 | 1.50847 / 60.83 | element 3, patent surface 17 |
| 6 | 208.4228 | 5.2 | 1.56907 / 71.3 | element 4, patent surface 16 |
| 7 | -7.758 | 0.3 | air | patent surface 15 |
| 8 | 136.8173 | 1.2 | 1.5213 / 52.55 | element 5, patent surface 14 |
| 9 | 11.8836 | 7.6 | 1.43875 / 94.97 | element 6, patent surface 13 |
| 10 | -8.1664 | 1.2 | 1.6134 / 43.84 | element 7, patent surface 12 |
| 11 | -30.1059 | 0.2 | air | patent surface 11 |
| 12 | 17.3464 | 3.3 | 1.43875 / 94.97 | element 8, patent surface 10 |
| 13 | -49.1 | 0.2 | air | patent surface 9 |
| 14 | 10.1918 | 6.9 | 1.56907 / 71.3 | element 9, patent surface 8 |
| 15 | -12.1967 | 1.2 | 1.6134 / 43.84 | element 10, patent surface 7 |
| 16 | 31.9094 | d5 | air | patent surface 6 |
| 17 | 79.0395 | 3 | 1.43875 / 94.97 | element 11, patent surface 5 |
| 18 | -9.917 | 1 | 1.6134 / 43.84 | element 12, patent surface 4 |
| 19 | -55.8093 | d2 | air | patent surface 3 |
| 20 | 3.1015 | 3.8173 | 1.7865 / 50 | element 13, patent surface 2 |
| 21 | 3.4694 | 0.32175 | air | patent surface 1, to the paraxial focus |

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
