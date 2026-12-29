# Microscope objective, 4 elements, 1 mm, NA 0.35

- lens: US3989317A/example-4
- source: US3989317A
- example: Example 4
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.35
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system". It has
4 elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the
side of the specimen 0.35. The printed magnification is 13.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.69846.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.101 | 0.378 | 1.51633 / 64.1 | element 1, patent surface 7 |
| 2 | -0.885 | 0.211 | 1.74077 / 27.8 | element 2, patent surface 6 |
| 3 | -2.332 | 0.359 | air | patent surface 5 |
| 4 | 1.345 | 0.39 | 1.51633 / 64.1 | element 3, patent surface 4 |
| 5 | infinity | 0.411 | air | patent surface 3 |
| 6 | 0.561 | 0.486 | 1.51633 / 64.1 | element 4, patent surface 2 |
| 7 | infinity | 0.164 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.164 after the last surface: the paraxial focus is at 0.090073. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 13.5: not a property of the lens alone, because it depends on the tube length or
  tube lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the plots of the patent are labelled up to an image height of 3.125, and the text gives a
  field number of about 7, but the patent does not print the magnification.
