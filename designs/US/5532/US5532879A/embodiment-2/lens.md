# Microscope objective, 5 elements, 1 mm, NA 0.13

- lens: US5532879A/embodiment-2
- source: US5532879A
- example: Embodiment 2
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.13
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens". It has 5
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.13.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.26.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.588 | 0.05 | 1.6228 / 57 | element 1, patent surface 9 |
| 2 | -2.245 | 0.03 | air | patent surface 8 |
| 3 | 0.273 | 0.09 | 1.60311 / 60.7 | element 2, patent surface 7 |
| 4 | -0.922 | 0.04 | 1.62004 / 36.3 | element 3, patent surface 6 |
| 5 | 0.366 | 0.04 | air | patent surface 5 |
| 6 | 2.334 | 0.03 | 1.60342 / 38.1 | element 4, patent surface 4 |
| 7 | 0.182 | 0.45 | air | patent surface 3 |
| 8 | 1.039 | 0.05 | 1.60311 / 60.7 | element 5, patent surface 2 |
| 9 | -0.575 | 0.43 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.43 after the last surface: the paraxial focus is at 0.19052. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.13 gives an RMS wavefront error of 0.003
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
