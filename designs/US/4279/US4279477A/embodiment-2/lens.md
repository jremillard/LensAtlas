# Microscope objective, 6 elements, 1 mm, NA 0.4

- lens: US4279477A/embodiment-2
- source: US4279477A
- example: Embodiment 2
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
| 1 | 6.2556 | 0.1892 | 1.43389 / 95.15 | element 1, patent surface 10 |
| 2 | -0.8289 | 0.1084 | 1.61659 / 36.63 | element 2, patent surface 9 |
| 3 | -2.2089 | 0.0315 | air | patent surface 8 |
| 4 | 1.0536 | 0.1765 | 1.48749 / 70.15 | element 3, patent surface 7 |
| 5 | 4.9133 | 1.261 | air | patent surface 6 |
| 6 | 0.4491 | 0.2144 | 1.43389 / 95.15 | element 4, patent surface 5 |
| 7 | -0.5852 | 0.0435 | 1.57957 / 53.75 | element 5, patent surface 4 |
| 8 | -4.4832 | 0.005 | air | patent surface 3 |
| 9 | 0.3818 | 0.2396 | 1.61659 / 36.63 | element 6, patent surface 2 |
| 10 | 0.2459 | 0.0048 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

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
