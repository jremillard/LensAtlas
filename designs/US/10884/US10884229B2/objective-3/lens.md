# Microscope objective, 17 elements, 1.802 mm, NA 1.45

- lens: US10884229B2/objective-3
- source: US10884229B2
- example: Objective 3
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.802
- numerical_aperture: 1.45
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion microscope objective". It
has 17 elements with spherical surfaces only. The focal length is 1.802 mm, the numerical aperture
on the side of the specimen 1.45. The printed magnification is 99.913. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.2258.
- Field: image heights up to 0.13.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8878 | 4.3375 | 1.738 / 32.33 | element 1, patent surface 27 |
| 2 | 22.079 | 1 | 1.51633 / 64.14 | element 2, patent surface 26 |
| 3 | 5.4713 | 1.1 | air | patent surface 25 |
| 4 | -16.1481 | 1 | 1.755 / 52.32 | element 3, patent surface 24 |
| 5 | 3.3075 | 1.7 | air | patent surface 23 |
| 6 | -2.3315 | 1 | 1.63775 / 42.41 | element 4, patent surface 22 |
| 7 | 10.1104 | 5.3476 | 1.56907 / 71.3 | element 5, patent surface 21 |
| 8 | -5.1902 | 0.15 | air | patent surface 20 |
| 9 | 28.8995 | 1 | 1.755 / 52.32 | element 6, patent surface 19 |
| 10 | 8.0374 | 3.7776 | 1.43875 / 94.66 | element 7, patent surface 18 |
| 11 | -12.8304 | 0.15 | air | patent surface 17 |
| 12 | 13.8019 | 1.1 | 1.755 / 52.32 | element 8, patent surface 16 |
| 13 | 6.7513 | 4.9349 | 1.43875 / 94.66 | element 9, patent surface 15 |
| 14 | -12.9929 | 1.2 | 1.755 / 52.32 | element 10, patent surface 14 |
| 15 | -38.3223 | 0.15 | air | patent surface 13 |
| 16 | 10.2507 | 4.9604 | 1.43875 / 94.66 | element 11, patent surface 12 |
| 17 | -12.289 | 1.3 | 1.63775 / 42.41 | element 12, patent surface 11 |
| 18 | 9.3615 | 5.5296 | 1.43875 / 94.66 | element 13, patent surface 10 |
| 19 | -12.0693 | 0.15 | air | patent surface 9 |
| 20 | 34.6539 | 2.0636 | 1.43875 / 94.66 | element 14, patent surface 8 |
| 21 | -26.7162 | 0.15 | air | patent surface 7 |
| 22 | 15.1633 | 2.7388 | 1.56907 / 71.3 | element 15, patent surface 6 |
| 23 | -57.0411 | 0.15 | air | patent surface 5 |
| 24 | 2.758 | 3.2449 | 1.804 / 46.53 | element 16, patent surface 4 |
| 25 | 2.5256 | 0.4895 | 1.51633 / 64.14 | element 17, patent surface 3 |
| 26 | infinity | 0.1502 | 1.51495 / 41 | patent surface 2 |
| 27 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 1 |
| 28 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.802 | mm | 0.00721 | printed | table or the text next to it |

## Printed but not compared

- Magnification 99.913: not a property of the lens alone, because it depends on the tube length or
  tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.45 gives an RMS wavefront error of 0.008
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an object height of 0.08 is 0.6 of the largest one.
