# Microscope objective, 8 elements, 1 mm, NA 0.65

- lens: US4280757A/embodiment-1
- source: US4280757A
- example: Embodiment 1
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 8 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.65. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.3.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4926 | 0.2051 | 1.6425 / 58.37 | element 1, patent surface 12 |
| 2 | 1.0258 | 0.6177 | 1.43389 / 95.15 | element 2, patent surface 11 |
| 3 | -1.1828 | 0.2076 | 1.50847 / 60.83 | element 3, patent surface 10 |
| 4 | -2.9945 | 2.0385 | air | patent surface 9 |
| 5 | 2.148 | 0.6177 | 1.43389 / 95.15 | element 4, patent surface 8 |
| 6 | -1.4447 | 0.173 | 1.56883 / 56.14 | element 5, patent surface 7 |
| 7 | -3.8496 | 0.0259 | air | patent surface 6 |
| 8 | 1.4916 | 0.4571 | 1.497 / 81.6 | element 6, patent surface 5 |
| 9 | -5.4807 | 0.0124 | air | patent surface 4 |
| 10 | 0.8122 | 0.6425 | 1.43389 / 95.15 | element 7, patent surface 3 |
| 11 | -1.226 | 0.3089 | 1.61659 / 36.63 | element 8, patent surface 2 |
| 12 | 0.9781 | 0.13041 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 5 to 12 |  | 1.11 | mm | 0.00888 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 4 |  | -35.27 | mm | 0.282 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.65 gives an RMS wavefront error of 0.163
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 10.5, but the table is scaled
  to a focal length of 1 and the patent does not print the real one.
