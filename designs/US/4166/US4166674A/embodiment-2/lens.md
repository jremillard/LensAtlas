# Microscope objective, 6 elements, 1 mm, NA 0.13

- lens: US4166674A/embodiment-2
- source: US4166674A
- example: Embodiment 2
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.13
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.13.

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
| 1 | 0.5686 | 0.1098 | 1.62041 / 60.27 | element 1, patent surface 10 |
| 2 | -6.5466 | 0.0146 | air | patent surface 9 |
| 3 | 0.2796 | 0.0797 | 1.497 / 81.34 | element 2, patent surface 8 |
| 4 | -0.8967 | 0.2283 | 1.5927 / 35.29 | element 3, patent surface 7 |
| 5 | 0.1362 | 0.1771 | air | patent surface 6 |
| 6 | -0.1352 | 0.0371 | 1.7352 / 41.08 | element 4, patent surface 5 |
| 7 | -0.7694 | 0.0911 | 1.755 / 52.33 | element 5, patent surface 4 |
| 8 | -0.2095 | 0.0238 | air | patent surface 3 |
| 9 | 0.6766 | 0.0713 | 1.795 / 45.27 | element 6, patent surface 2 |
| 10 | -0.9961 | 0.3603 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.3603 after the last surface: the paraxial focus is at 0.11322. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.13 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 30, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
