# Microscope objective, 11 elements, 1 mm, NA 0.7

- lens: US4588264A/embodiment-1
- source: US4588264A
- example: Embodiment 1
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K. K. from the patent "Microscope objective lens". It has 11
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.7.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.4.
- Field: image heights up to 0.0653.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3732 | 0.4297 | 1.74127 / 27.66 | element 1, patent surface 17 |
| 2 | -3.3732 | 0.7161 | 1.74868 / 52.36 | element 2, patent surface 16 |
| 3 | 1.2321 | 2.7785 | air | patent surface 15 |
| 4 | -3.7356 | 0.3724 | 1.71763 / 48.03 | element 3, patent surface 14 |
| 5 | 19.194 | 1.7616 | 1.49805 / 82.32 | element 4, patent surface 13 |
| 6 | -2.3409 | 0.0086 | air | patent surface 12 |
| 7 | 18.1066 | 0.2864 | 1.61705 / 54.13 | element 5, patent surface 11 |
| 8 | 3.4367 | 1.7187 | 1.43388 / 95.57 | element 6, patent surface 10 |
| 9 | -2.9229 | 0.2864 | 1.75031 / 35.26 | element 7, patent surface 9 |
| 10 | -6.5873 | 0.0286 | air | patent surface 8 |
| 11 | 4.8696 | 1.8619 | 1.43388 / 95.57 | element 8, patent surface 7 |
| 12 | -3.3514 | 0.5442 | 1.75716 / 31.71 | element 9, patent surface 6 |
| 13 | -6.0714 | 0.0086 | air | patent surface 5 |
| 14 | 3.7418 | 0.7877 | 1.49805 / 82.32 | element 10, patent surface 4 |
| 15 | 32.1403 | 0.0086 | air | patent surface 3 |
| 16 | 1.8908 | 0.802 | 1.62254 / 53.07 | element 11, patent surface 2 |
| 17 | 3.2947 | 1.7736 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 1.7736 after the last surface: the paraxial focus is at 1.7569. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.7 gives an RMS wavefront error of 0.088
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 13.5, at a magnification of
  60. The table is scaled to a focal length of 1. The patent does not print the real focal length.
  It follows as 3.445 from the 245 mm between specimen and image that the text gives for the plots.
  The height here is 13.5 divided by both.
