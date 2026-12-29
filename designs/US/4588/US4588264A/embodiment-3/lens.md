# Microscope objective, 13 elements, 1 mm, NA 0.9

- lens: US4588264A/embodiment-3
- source: US4588264A
- example: Embodiment 3
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K. K. from the patent "Microscope objective lens". It has 13
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.9.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.8.
- Field: image heights up to 0.0667.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0819 | 0.6848 | 1.614 / 30.72 | element 1, patent surface 20 |
| 2 | -2.0436 | 0.4158 | 1.69758 / 55.72 | element 2, patent surface 19 |
| 3 | 2.0436 | 0.5136 | air | patent surface 18 |
| 4 | -1.8403 | 1.2717 | 1.71356 / 53.98 | element 3, patent surface 17 |
| 5 | 10.7367 | 4.4021 | 1.49805 / 82.32 | element 4, patent surface 16 |
| 6 | -3.4756 | 0.8755 | air | patent surface 15 |
| 7 | 20.4677 | 0.3913 | 1.48743 / 70.24 | element 5, patent surface 14 |
| 8 | 4.158 | 2.9347 | 1.43388 / 95.57 | element 6, patent surface 13 |
| 9 | -4.2152 | 0.9782 | 1.75031 / 35.26 | element 7, patent surface 12 |
| 10 | -15.1363 | 0.0245 | air | patent surface 11 |
| 11 | 8.608 | 2.8858 | 1.43388 / 95.57 | element 8, patent surface 10 |
| 12 | -4.5979 | 1.7951 | 1.7571 / 31.7 | element 9, patent surface 9 |
| 13 | -10.6872 | 0.0245 | air | patent surface 8 |
| 14 | 7.1415 | 2.1032 | 1.6142 / 30.73 | element 10, patent surface 7 |
| 15 | -185.0551 | 0.0489 | air | patent surface 6 |
| 16 | 3.0604 | 2.2108 | 1.49805 / 82.32 | element 11, patent surface 5 |
| 17 | -21.5169 | 0.9196 | 1.75471 / 27.66 | element 12, patent surface 4 |
| 18 | 3.5948 | 0.0245 | air | patent surface 3 |
| 19 | 1.619 | 0.9782 | 1.74868 / 52.36 | element 13, patent surface 2 |
| 20 | 3.082 | 0.74011 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.202
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 13.5, at a magnification of
  100. The table is scaled to a focal length of 1. The patent does not print the real focal length.
  It follows as 2.024 from the 245 mm between specimen and image that the text gives for the plots.
  The height here is 13.5 divided by both.
