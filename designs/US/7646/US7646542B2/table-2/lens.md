# Microscope objective, 14 elements, 17.95 mm, NA 0.8

- lens: US7646542B2/table-2
- source: US7646542B2
- example: Table 2
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.95
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Microscope objective lens". It has 14
elements with spherical surfaces only. The focal length is 17.95 mm, the numerical aperture on the
side of the specimen 0.8.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 28.72.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.6884 | 5.4523 | 1.673 / 38.15 | element 1, patent surface 23 |
| 2 | 486.9661 | 3.3962 | 1.51633 / 64.14 | element 2, patent surface 22 |
| 3 | 57.7601 | 0.5248 | air | patent surface 21 |
| 4 | 14.3451 | 6.5584 | 1.43875 / 94.93 | element 3, patent surface 20 |
| 5 | 28.9605 | 2.503 | 1.788 / 47.37 | element 4, patent surface 19 |
| 6 | 10.7118 | 9.4155 | air | patent surface 18 |
| 7 | -15.1661 | 2.1 | 1.6134 / 44.27 | element 5, patent surface 17 |
| 8 | 35.2899 | 6.3026 | 1.43875 / 94.93 | element 6, patent surface 16 |
| 9 | -16.67 | 0.1279 | air | patent surface 15 |
| 10 | 22.5419 | 7.7124 | 1.43875 / 94.93 | element 7, patent surface 14 |
| 11 | -15.83 | 2.4 | 1.7725 / 49.6 | element 8, patent surface 13 |
| 12 | 154.047 | 0.4724 | air | patent surface 12 |
| 13 | 26.1937 | 4.016 | 1.497 / 81.54 | element 9, patent surface 11 |
| 14 | -177.3687 | 1.2807 | air | patent surface 10 |
| 15 | -58.226 | 2.5 | 1.7725 / 49.6 | element 10, patent surface 9 |
| 16 | 23.4122 | 8.5103 | 1.497 / 81.54 | element 11, patent surface 8 |
| 17 | -22.8619 | 0.6147 | air | patent surface 7 |
| 18 | 22.1261 | 5.3088 | 1.497 / 81.54 | element 12, patent surface 6 |
| 19 | -123.3491 | 0.1634 | air | patent surface 5 |
| 20 | 11.3001 | 6.314 | 1.603 / 65.44 | element 13, patent surface 4 |
| 21 | 10.1532 | 0.435 | air | patent surface 3 |
| 22 | 8.4983 | 7.435 | 1.788 / 47.37 | element 14, patent surface 2 |
| 23 | 6.2893 | 1.48382 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.95 | mm | 0.0718 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a largest image height of 11, but no magnification.
