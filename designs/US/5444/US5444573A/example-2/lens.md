# Microscope objective, 10 elements, 4.5 mm, NA 0.85

- lens: US5444573A/example-2
- source: US5444573A
- example: Example 2
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.85
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has
10 elements with spherical surfaces only. The focal length is 4.5 mm, the numerical aperture on the
side of the specimen 0.85.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.65.
- Field: image heights up to 0.3312.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.079 | 1.25 | 1.51821 / 65.04 | element 1, patent surface 15 |
| 2 | 67.9051 | 2.78 | 1.59551 / 39.21 | element 2, patent surface 14 |
| 3 | -9.7705 | 17.0784 | air | patent surface 13 |
| 4 | 407.0275 | 1.0274 | 1.6134 / 43.84 | element 3, patent surface 12 |
| 5 | 10.8692 | 4.69 | 1.43389 / 95.15 | element 4, patent surface 11 |
| 6 | -6.2194 | 1.3 | 1.6134 / 43.84 | element 5, patent surface 10 |
| 7 | -30.0783 | 0.95 | air | patent surface 9 |
| 8 | 11.3227 | 4.78 | 1.43389 / 95.15 | element 6, patent surface 8 |
| 9 | -9.4694 | 1.2 | 1.59551 / 39.21 | element 7, patent surface 7 |
| 10 | -14.2443 | 0.3 | air | patent surface 6 |
| 11 | 11.4787 | 4.06 | 1.43389 / 95.15 | element 8, patent surface 5 |
| 12 | -9.3593 | 1.23 | 1.6968 / 56.49 | element 9, patent surface 4 |
| 13 | -33.6687 | 0.15 | air | patent surface 3 |
| 14 | 3.5069 | 4.83 | 1.6968 / 56.49 | element 10, patent surface 2 |
| 15 | 1.9916 | 0.52175 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | text: "In each Example, the focal length of the objective is f=4.5 mm" |

## Printed but not compared

- Settings of the correction collar for other cover glasses.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  40, and the light is traced backwards here.
