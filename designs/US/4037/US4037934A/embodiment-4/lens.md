# Microscope objective, 8 elements, 1 mm, NA 0.95

- lens: US4037934A/embodiment-4
- source: US4037934A
- example: Embodiment 4
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has 8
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
| 1 | -45.024 | 0.263 | 1.487 / 70.2 | element 1, patent surface 13 |
| 2 | 3.255 | 0.956 | 1.434 / 95.2 | element 2, patent surface 12 |
| 3 | -1.143 | 0.263 | 1.618 / 63.4 | element 3, patent surface 11 |
| 4 | -9.768 | 0.359 | air | patent surface 10 |
| 5 | 3.59 | 0.478 | 1.618 / 63.4 | element 4, patent surface 9 |
| 6 | -8.052 | 0.048 | air | patent surface 8 |
| 7 | 1.553 | 0.837 | 1.487 / 84.5 | element 5, patent surface 7 |
| 8 | -2.17 | 0.239 | 1.689 / 31.1 | element 6, patent surface 6 |
| 9 | 7.246 | 0.179 | air | patent surface 5 |
| 10 | 1.113 | 0.394 | 1.434 / 95.2 | element 7, patent surface 4 |
| 11 | 4.929 | 0.019 | air | patent surface 3 |
| 12 | 0.704 | 0.598 | 1.774 / 49.4 | element 8, patent surface 2 |
| 13 | 0.911 | 0.129 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.129 | mm | 0.000516 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.95 gives an RMS wavefront error of 0.088
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 21, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
