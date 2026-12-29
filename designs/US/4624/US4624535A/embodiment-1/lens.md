# Microscope objective, 7 elements, 1 mm, NA 0.4

- lens: US4624535A/embodiment-1
- source: US4624535A
- example: Embodiment 1
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.4. The printed magnification is 20.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.8.
- Field: image heights up to 0.0685.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.726 | 0.618 | 1.6968 / 56.49 | element 1, patent surface 12 |
| 2 | -12.571 | 0.429 | 1.697 / 48.51 | element 2, patent surface 11 |
| 3 | -1.328 | 1.012 | air | patent surface 10 |
| 4 | -10.464 | 0.531 | 1.48749 / 70.15 | element 3, patent surface 9 |
| 5 | -1.658 | 0.058 | air | patent surface 8 |
| 6 | 3.38 | 0.515 | 1.497 / 81.61 | element 4, patent surface 7 |
| 7 | -1.282 | 0.322 | 1.80518 / 25.43 | element 5, patent surface 6 |
| 8 | 359.613 | 0.509 | air | patent surface 5 |
| 9 | 1.378 | 0.392 | 1.5927 / 35.29 | element 6, patent surface 4 |
| 10 | -37.389 | 0.142 | air | patent surface 3 |
| 11 | 0.998 | 0.667 | 1.61405 / 54.95 | element 7, patent surface 2 |
| 12 | 0.569 | 0.521 | air | patent surface 1 |
| 13 | infinity | 0.022 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.022 after the last surface: the paraxial focus is at -0.057277. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 10.34, at a magnification of
  20. The table is scaled to a focal length of 1. The patent does not print the real focal length.
  It follows as 7.547 from the text, which gives a cover glass of 2 mm as 0.265 of the focal length.
  The height here is 10.34 divided by both.
