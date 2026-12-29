# Microscope objective, 9 elements, 18 mm, NA 0.4

- lens: US11067782B2/embodiment-2
- source: US11067782B2
- example: Embodiment 2
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 9
elements with spherical surfaces only. The focal length is 18 mm, the numerical aperture on the side
of the specimen 0.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 1.1.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.4114 | 3.5506 | 1.43875 / 94.66 | element 1, patent surface 16 |
| 2 | 80.1116 | 0.2477 | air | patent surface 15 |
| 3 | 9.51 | 4.1976 | 1.43875 / 94.66 | element 2, patent surface 14 |
| 4 | -4894.9503 | 2.9253 | 1.51633 / 64.14 | element 3, patent surface 13 |
| 5 | 4.999 | 5.3154 | air | patent surface 12 |
| 6 | -7.3204 | 5.8075 | 1.51633 / 64.14 | element 4, patent surface 11 |
| 7 | 9.6194 | 4.8192 | 1.43875 / 94.66 | element 5, patent surface 10 |
| 8 | -15.5835 | 0.5799 | air | patent surface 9 |
| 9 | 18.2055 | 4.5858 | 1.43875 / 94.66 | element 6, patent surface 8 |
| 10 | -15.1824 | 0.0001 | air | patent surface 7 |
| 11 | 18.0798 | 2.8156 | 1.43875 / 94.66 | element 7, patent surface 6 |
| 12 | -133.1377 | 0.0007 | air | patent surface 5 |
| 13 | 12.3222 | 3.4892 | 1.497 / 81.54 | element 8, patent surface 4 |
| 14 | -13.1778 | 5.8075 | 1.61336 / 44.49 | element 9, patent surface 3 |
| 15 | 10.8352 | 3.6857 | air | patent surface 2 |
| 16 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 1 |
| 17 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.009
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
