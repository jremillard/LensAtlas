# Microscope objective, 15 elements, 3 mm, NA 1.407

- lens: US10884229B2/objective-1
- source: US10884229B2
- example: Objective 1
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.407
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion microscope objective". It
has 15 elements with spherical surfaces only. The focal length is 3 mm, the numerical aperture on
the side of the specimen 1.407. The printed magnification is 59.997. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.442.
- Field: image heights up to 0.22.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7389 | 4.0191 | 1.738 / 32.33 | element 1, patent surface 25 |
| 2 | 88.9884 | 2.0575 | air | patent surface 24 |
| 3 | -19.7083 | 0.6719 | 1.7725 / 49.6 | element 2, patent surface 23 |
| 4 | 4.2921 | 2.7299 | air | patent surface 22 |
| 5 | -3.2192 | 3.0573 | 1.83481 / 42.74 | element 3, patent surface 21 |
| 6 | -27.2052 | 3.3233 | 1.56907 / 71.3 | element 4, patent surface 20 |
| 7 | -6.327 | 0.15 | air | patent surface 19 |
| 8 | 477.429 | 2.6476 | 1.56907 / 71.3 | element 5, patent surface 18 |
| 9 | -11.447 | 0.15 | air | patent surface 17 |
| 10 | 75.6786 | 0.5 | 1.61336 / 44.49 | element 6, patent surface 16 |
| 11 | 7.6348 | 7.079 | 1.43875 / 94.66 | element 7, patent surface 15 |
| 12 | -9.7119 | 0.5 | 1.63775 / 42.41 | element 8, patent surface 14 |
| 13 | -43.1492 | 0.15 | air | patent surface 13 |
| 14 | 11.9231 | 5.7586 | 1.43875 / 94.66 | element 9, patent surface 12 |
| 15 | -15.7885 | 0.5 | 1.63775 / 42.41 | element 10, patent surface 11 |
| 16 | 11.1433 | 4.6001 | 1.43875 / 94.66 | element 11, patent surface 10 |
| 17 | -47.7023 | 0.15 | air | patent surface 9 |
| 18 | 25.852 | 3.5431 | 1.56907 / 71.3 | element 12, patent surface 8 |
| 19 | -21.4823 | 0.15 | air | patent surface 7 |
| 20 | 13.4193 | 1.7004 | 1.56907 / 71.3 | element 13, patent surface 6 |
| 21 | 31.7782 | 0.15 | air | patent surface 5 |
| 22 | 3.9835 | 5.1423 | 1.83481 / 42.74 | element 14, patent surface 4 |
| 23 | 1.3539 | 0.5525 | 1.51633 / 64.14 | element 15, patent surface 3 |
| 24 | infinity | 0.1804 | 1.51495 / 41 | patent surface 2 |
| 25 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 1 |
| 26 | infinity | -0.00828 | air | patent surface 0, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |

## Printed but not compared

- Magnification 59.997: not a property of the lens alone, because it depends on the tube length or
  tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.407 gives an RMS wavefront error of
  0.018 waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an object height of 0.13 is 0.6 of the largest one.
