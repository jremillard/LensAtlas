# Microscope objective, 14 elements, 3 mm, NA 1.5

- lens: US10324269B2/objective-2
- source: US10324269B2
- example: Objective 2
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.5
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion objective". It has 14
elements with spherical surfaces only. The focal length is 3 mm, the numerical aperture on the side
of the specimen 1.5. The printed magnification is 60. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.
- Field: image heights up to 0.1833.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.3961 | 2.536 | 1.80518 / 25.42 | element 1, patent surface 25 |
| 2 | 12 | 0.5 | air | patent surface 24 |
| 3 | 10.3549 | 3.461 | 1.7725 / 49.6 | element 2, patent surface 23 |
| 4 | 3.4655 | 4.37 | air | patent surface 22 |
| 5 | -3.8526 | 0.597 | 1.63775 / 42.41 | element 3, patent surface 21 |
| 6 | 13.6512 | 5.523 | 1.43875 / 94.93 | element 4, patent surface 20 |
| 7 | -6.4418 | 0.15 | air | patent surface 19 |
| 8 | 34.4139 | 4.759 | 1.43875 / 94.93 | element 5, patent surface 18 |
| 9 | -12.1423 | 0.25 | air | patent surface 17 |
| 10 | 48.0863 | 0.475 | 1.63775 / 42.41 | element 6, patent surface 16 |
| 11 | 8.2794 | 6.542 | 1.43875 / 94.93 | element 7, patent surface 15 |
| 12 | -14.1108 | 0.523 | 1.63775 / 42.41 | element 8, patent surface 14 |
| 13 | -45.2348 | 0.283 | air | patent surface 13 |
| 14 | 10.1926 | 4.357 | 1.43875 / 94.93 | element 9, patent surface 12 |
| 15 | 75.5769 | 0.523 | 1.738 / 32.26 | element 10, patent surface 11 |
| 16 | 8.042 | 7.37 | 1.43875 / 94.93 | element 11, patent surface 10 |
| 17 | -12.6465 | 0.15 | air | patent surface 9 |
| 18 | 7.2578 | 1.597 | 1.883 / 40.76 | element 12, patent surface 8 |
| 19 | 10 | 0.1 | air | patent surface 7 |
| 20 | 3.4989 | 4.088 | 1.883 / 40.76 | element 13, patent surface 6 |
| 21 | 2.9657 | 0.6 | 1.51633 / 64.14 | element 14, patent surface 5 |
| 22 | infinity | 0.143 | 1.51495 / 41 | patent surface 4 |
| 23 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 3 |
| 24 | infinity | 0 | air | patent surface 2, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.143 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.5 gives an RMS wavefront error of 0.042
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 22 and a magnification of 60.
