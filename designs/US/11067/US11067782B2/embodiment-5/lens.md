# Microscope objective, 9 elements, 18 mm, NA 0.4

- lens: US11067782B2/embodiment-5
- source: US11067782B2
- example: Embodiment 5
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
| 1 | 13.3555 | 3.5499 | 1.43875 / 94.66 | element 1, patent surface 16 |
| 2 | 150.4251 | 0.2455 | air | patent surface 15 |
| 3 | 10.3743 | 4.1912 | 1.43875 / 94.66 | element 2, patent surface 14 |
| 4 | -57.3403 | 2.9219 | 1.51633 / 64.14 | element 3, patent surface 13 |
| 5 | 5.2899 | 5.6266 | air | patent surface 12 |
| 6 | -7.0784 | 4.4936 | 1.51633 / 64.14 | element 4, patent surface 11 |
| 7 | 9.3243 | 4.8153 | 1.43875 / 94.66 | element 5, patent surface 10 |
| 8 | -12.6425 | 1.6907 | air | patent surface 9 |
| 9 | 17.9913 | 4.4714 | 1.43875 / 94.66 | element 6, patent surface 8 |
| 10 | -15.4487 | 0.1753 | air | patent surface 7 |
| 11 | 13.1885 | 2.8056 | 1.43875 / 94.66 | element 7, patent surface 6 |
| 12 | -140.679 | 0.1967 | air | patent surface 5 |
| 13 | 12.5828 | 3.4815 | 1.43875 / 94.66 | element 8, patent surface 4 |
| 14 | -12.8014 | 4.1434 | 1.61336 / 44.49 | element 9, patent surface 3 |
| 15 | 10.0734 | 3.7134 | air | patent surface 2 |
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
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.004
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
