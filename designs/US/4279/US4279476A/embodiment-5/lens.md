# Microscope objective, 6 elements, 1 mm, NA 0.65

- lens: US4279476A/embodiment-5
- source: US4279476A
- example: Embodiment 5
- type: microscope objective
- elements: 6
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
microscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.65.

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
- Field: image heights up to 0.055.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.9572 | 0.441 | 1.48749 / 70.15 | element 1, patent surface 10 |
| 2 | -1.6259 | 0.169 | 1.6779 / 53.36 | element 2, patent surface 9 |
| 3 | -5.3474 | 4.5 | air | patent surface 8 |
| 4 | 1.334 | 0.448 | 1.497 / 81.6 | element 3, patent surface 7 |
| 5 | -0.8746 | 0.115 | 1.74 / 31.7 | element 4, patent surface 6 |
| 6 | 7.5229 | 0.013 | air | patent surface 5 |
| 7 | 1.0426 | 0.298 | 1.726 / 53.56 | element 5, patent surface 4 |
| 8 | -5.7075 | 0.011 | air | patent surface 3 |
| 9 | 0.5906 | 0.583 | 1.7725 / 49.6 | element 6, patent surface 2 |
| 10 | 0.3253 | 0.0933 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0051 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.65 gives an RMS wavefront error of 0.042
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 2.2 in units of the focal
  length, at a magnification of 40, and the light is traced backwards here.
