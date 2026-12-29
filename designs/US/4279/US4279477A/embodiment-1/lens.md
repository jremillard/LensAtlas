# Microscope objective, 6 elements, 1 mm, NA 0.4

- lens: US4279477A/embodiment-1
- source: US4279477A
- example: Embodiment 1
- type: microscope objective
- elements: 6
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
microscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.4. The printed magnification is 10.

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
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.5056 | 0.1894 | 1.43389 / 95.15 | element 1, patent surface 10 |
| 2 | -0.8443 | 0.1086 | 1.61659 / 36.63 | element 2, patent surface 9 |
| 3 | -2.3172 | 0.0316 | air | patent surface 8 |
| 4 | 1.0139 | 0.1768 | 1.48749 / 70.15 | element 3, patent surface 7 |
| 5 | 3.6847 | 1.2629 | air | patent surface 6 |
| 6 | 0.4488 | 0.1894 | 1.43389 / 95.15 | element 4, patent surface 5 |
| 7 | -0.5891 | 0.0436 | 1.57957 / 53.75 | element 5, patent surface 4 |
| 8 | -4.3251 | 0.0051 | air | patent surface 3 |
| 9 | 0.3664 | 0.2399 | 1.61659 / 36.63 | element 6, patent surface 2 |
| 10 | 0.2293 | 0.00505 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 6 to 10 |  | 1.08 | mm | 0.00864 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 5 |  | 1.99 | mm | 0.0159 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.053
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 10.5, but the table is scaled
  to a focal length of 1 and the patent does not print the real one.
