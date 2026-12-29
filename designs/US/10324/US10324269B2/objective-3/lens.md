# Microscope objective, 15 elements, 3 mm, NA 1.5

- lens: US10324269B2/objective-3
- source: US10324269B2
- example: Objective 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.5
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion objective". It has 15
elements with spherical surfaces only. The focal length is 3 mm, the numerical aperture on the side
of the specimen 1.5. The printed magnification is 60. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The focal length of a lens group that ends inside glass is 1 / power, as in the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.
- Field: image heights up to 0.1833.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1561 | 2.737 | 1.7847 / 26.29 | element 1, patent surface 26 |
| 2 | 9.9919 | 4.346 | 1.7725 / 49.6 | element 2, patent surface 25 |
| 3 | 3.1086 | 4.018 | air | patent surface 24 |
| 4 | -4.175 | 0.57 | 1.63775 / 42.41 | element 3, patent surface 23 |
| 5 | 10.4018 | 5.038 | 1.43875 / 94.93 | element 4, patent surface 22 |
| 6 | -7.0141 | 0.15 | air | patent surface 21 |
| 7 | 35.9049 | 5.468 | 1.43875 / 94.93 | element 5, patent surface 20 |
| 8 | -10.3799 | 0.249 | air | patent surface 19 |
| 9 | 27.1528 | 0.485 | 1.63775 / 42.41 | element 6, patent surface 18 |
| 10 | 8.6066 | 7.533 | 1.43875 / 94.93 | element 7, patent surface 17 |
| 11 | -11.4502 | 0.502 | 1.63775 / 42.41 | element 8, patent surface 16 |
| 12 | -36.573 | 0.366 | air | patent surface 15 |
| 13 | 10.5162 | 3.517 | 1.43875 / 94.93 | element 9, patent surface 14 |
| 14 | 30.4208 | 0.474 | 1.738 / 32.26 | element 10, patent surface 13 |
| 15 | 8.042 | 6.797 | 1.43875 / 94.93 | element 11, patent surface 12 |
| 16 | -16.1699 | 0.15 | air | patent surface 11 |
| 17 | 132.2999 | 1.2 | 1.883 / 40.76 | element 12, patent surface 10 |
| 18 | -49.7862 | 0.15 | air | patent surface 9 |
| 19 | 8.8357 | 0.924 | 1.883 / 40.76 | element 13, patent surface 8 |
| 20 | 10 | 0.1 | air | patent surface 7 |
| 21 | 3.2561 | 3.705 | 1.883 / 40.76 | element 14, patent surface 6 |
| 22 | 2.8462 | 0.667 | 1.51633 / 64.14 | element 15, patent surface 5 |
| 23 | infinity | 0.144 | 1.51495 / 41 | patent surface 4 |
| 24 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 3 |
| 25 | infinity | 0 | air | patent surface 2, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 17 to 22 |  | 4.04 | mm | 0.0323 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 7 to 16 |  | 14.3 | mm | 0.114 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 6 |  | -13.82 | mm | 0.111 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Working distance 0.144 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.5 gives an RMS wavefront error of 0.055
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 22 and a magnification of 60.
