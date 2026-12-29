# Microscope objective, 14 elements, 3 mm, NA 1.4

- lens: US5517360A/example-1
- source: US5517360A
- example: Example 1
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Immersion microscope
objective". It has 14 elements with spherical surfaces only. The focal length is 3 mm, the numerical
aperture on the side of the specimen 1.4. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4.
- Field: image heights up to 0.15.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.4836 | 6.7011 | 1.80518 / 25.43 | element 1, patent surface 21 |
| 2 | -270.3729 | 2.0409 | 1.74 / 31.71 | element 2, patent surface 20 |
| 3 | 3.4631 | 3.2 | air | patent surface 19 |
| 4 | -3.0648 | 1 | 1.6765 / 37.54 | element 3, patent surface 18 |
| 5 | 8.8483 | 5.734 | 1.618 / 63.38 | element 4, patent surface 17 |
| 6 | -7.866 | 0.15 | air | patent surface 16 |
| 7 | -145.8837 | 3.1 | 1.456 / 90.31 | element 5, patent surface 15 |
| 8 | -8.7662 | 0.3 | air | patent surface 14 |
| 9 | 37.6734 | 1 | 1.74 / 31.71 | element 6, patent surface 13 |
| 10 | 16.9602 | 6.5 | 1.43875 / 94.97 | element 7, patent surface 12 |
| 11 | -6.4981 | 1 | 1.6765 / 37.54 | element 8, patent surface 11 |
| 12 | -25.511 | 0.15 | air | patent surface 10 |
| 13 | 17.4921 | 4.5 | 1.43875 / 94.97 | element 9, patent surface 9 |
| 14 | -18.9938 | 1 | 1.6134 / 43.84 | element 10, patent surface 8 |
| 15 | 10.4406 | 5.3 | 1.497 / 81.61 | element 11, patent surface 7 |
| 16 | -11.0685 | 0.3 | air | patent surface 6 |
| 17 | 8.7588 | 2.1418 | 1.56907 / 71.3 | element 12, patent surface 5 |
| 18 | 20.4857 | 0.1 | air | patent surface 4 |
| 19 | 3.2177 | 3.84 | 1.883 / 40.78 | element 13, patent surface 3 |
| 20 | 1.8192 | 0.6 | 1.51633 / 64.15 | element 14, patent surface 2 |
| 21 | infinity | 0.14 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 22 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 9, at a magnification of 60,
  and the light is traced backwards here.
