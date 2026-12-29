# Microscope objective, 14 elements, 3 mm, NA 1.5

- lens: US10324269B2/lens-1
- source: US10324269B2
- example: Lens table 1 of the patent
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
| 1 | 7.3475 | 2.719 | 1.7847 / 26.29 | element 1, patent surface 24 |
| 2 | 11.08 | 4.361 | 1.7725 / 49.6 | element 2, patent surface 23 |
| 3 | 3.3463 | 4.272 | air | patent surface 22 |
| 4 | -3.7146 | 0.578 | 1.63775 / 42.41 | element 3, patent surface 21 |
| 5 | 12.7768 | 5.386 | 1.43875 / 94.93 | element 4, patent surface 20 |
| 6 | -6.3796 | 0.15 | air | patent surface 19 |
| 7 | 24.5259 | 5.141 | 1.43875 / 94.93 | element 5, patent surface 18 |
| 8 | -12.2183 | 0.25 | air | patent surface 17 |
| 9 | 32.0204 | 0.564 | 1.63775 / 42.41 | element 6, patent surface 16 |
| 10 | 7.8092 | 7.275 | 1.43875 / 94.93 | element 7, patent surface 15 |
| 11 | -14.4615 | 0.565 | 1.63775 / 42.41 | element 8, patent surface 14 |
| 12 | -45.4925 | 0.311 | air | patent surface 13 |
| 13 | 10.2544 | 3.659 | 1.43875 / 94.93 | element 9, patent surface 12 |
| 14 | 28.0828 | 0.573 | 1.738 / 32.26 | element 10, patent surface 11 |
| 15 | 8.042 | 7.376 | 1.43875 / 94.93 | element 11, patent surface 10 |
| 16 | -13.0236 | 0.15 | air | patent surface 9 |
| 17 | 7.6719 | 1.306 | 1.883 / 40.76 | element 12, patent surface 8 |
| 18 | 10 | 0.1 | air | patent surface 7 |
| 19 | 3.3067 | 3.649 | 1.883 / 40.76 | element 13, patent surface 6 |
| 20 | 3.0323 | 0.756 | 1.51633 / 64.14 | element 14, patent surface 5 |
| 21 | infinity | 0.152 | 1.51495 / 41 | patent surface 4 |
| 22 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 3 |
| 23 | infinity | 0 | air | patent surface 2, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 17 to 20 |  | 4.29 | mm | 0.0343 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 7 to 16 |  | 15.05 | mm | 0.12 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 6 |  | -15.1443 | mm | 0.121 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Working distance 0.152 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.5 gives an RMS wavefront error of 0.081
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 22 and a magnification of 60.
