# Microscope objective, 7 elements, 1 mm, NA 0.95

- lens: US4037934A/embodiment-3
- source: US4037934A
- example: Embodiment 3
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has 7
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.95.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.9.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.664 | 0.759 | 1.486 / 84.5 | element 1, patent surface 12 |
| 2 | -1.253 | 0.173 | 1.618 / 63.4 | element 2, patent surface 11 |
| 3 | -6.84 | 0.518 | air | patent surface 10 |
| 4 | 5.536 | 0.38 | 1.618 / 63.4 | element 3, patent surface 9 |
| 5 | -71.639 | 0.069 | air | patent surface 8 |
| 6 | 1.303 | 1.07 | 1.4339 / 95.2 | element 4, patent surface 7 |
| 7 | -1.723 | 0.138 | 1.74 / 31.7 | element 5, patent surface 6 |
| 8 | 11.338 | 0.155 | air | patent surface 5 |
| 9 | 1.219 | 0.414 | 1.487 / 84.5 | element 6, patent surface 4 |
| 10 | 10.335 | 0.017 | air | patent surface 3 |
| 11 | 0.604 | 0.587 | 1.774 / 49.4 | element 7, patent surface 2 |
| 12 | 0.819 | 0.094 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.094 after the last surface: the paraxial focus is at 0.11617. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to a field number of 21, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
