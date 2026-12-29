# Microscope objective, 9 elements, 18 mm, NA 0.4

- lens: US11067782B2/embodiment-1
- source: US11067782B2
- example: Embodiment 1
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
| 1 | 13.7504 | 3.53 | 1.43875 / 94.66 | element 1, patent surface 16 |
| 2 | 199.538 | 0.2264 | air | patent surface 15 |
| 3 | 10.1954 | 4.17 | 1.43875 / 94.66 | element 2, patent surface 14 |
| 4 | -70.4239 | 2.9001 | 1.51633 / 64.14 | element 3, patent surface 13 |
| 5 | 5.268 | 5.7114 | air | patent surface 12 |
| 6 | -7.2434 | 4.4901 | 1.51633 / 64.14 | element 4, patent surface 11 |
| 7 | 9.1339 | 4.81 | 1.43875 / 94.66 | element 5, patent surface 10 |
| 8 | -12.8039 | 1.6867 | air | patent surface 9 |
| 9 | 18.4565 | 4.4811 | 1.43875 / 94.66 | element 6, patent surface 8 |
| 10 | -14.7946 | 0.2005 | air | patent surface 7 |
| 11 | 18.6353 | 2.8103 | 1.43875 / 94.66 | element 7, patent surface 6 |
| 12 | -125.8891 | 0.2002 | air | patent surface 5 |
| 13 | 10.5755 | 3.4801 | 1.497 / 81.54 | element 8, patent surface 4 |
| 14 | -12.1766 | 4.2209 | 1.61336 / 44.49 | element 9, patent surface 3 |
| 15 | 8.3986 | 3.7115 | air | patent surface 2 |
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
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.006
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
