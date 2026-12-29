# Microscope objective, 13 elements, 4.5 mm, NA 0.9

- lens: US7158310B2/embodiment-7
- source: US7158310B2
- example: Embodiment 7
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens system for
microscope". It has 13 elements with spherical surfaces only. The focal length is 4.5 mm, the
numerical aperture on the side of the specimen 0.9. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.1.
- Field: image heights up to 0.3312.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1329 | 2.15 | 1.738 / 32.26 | element 1, patent surface 22 |
| 2 | 8.9051 | 2.437 | air | patent surface 21 |
| 3 | infinity | 1 | 1.61336 / 44.49 | element 2, patent surface 20 |
| 4 | 4.5107 | 2.5 | air | patent surface 19 |
| 5 | -6.4412 | 1 | 1.51633 / 64.14 | element 3, patent surface 18 |
| 6 | 7.8019 | 3.2775 | 1.497 / 81.54 | element 4, patent surface 17 |
| 7 | -12.118 | 0.2546 | air | patent surface 16 |
| 8 | infinity | 2.4509 | 1.43875 / 94.93 | element 5, patent surface 15 |
| 9 | -9.2864 | 1.5 | 1.61336 / 44.49 | element 6, patent surface 14 |
| 10 | -15.5065 | 0.445 | air | patent surface 13 |
| 11 | 45.9757 | 1.3951 | 1.43875 / 94.93 | element 7, patent surface 12 |
| 12 | -41.6145 | 0.3034 | air | patent surface 11 |
| 13 | 11.0503 | 5.0836 | 1.43875 / 94.93 | element 8, patent surface 10 |
| 14 | -9.1509 | 1.65 | 1.61336 / 44.49 | element 9, patent surface 9 |
| 15 | infinity | 0.7549 | air | patent surface 8 |
| 16 | 8.7137 | 4.926 | 1.43875 / 94.93 | element 10, patent surface 7 |
| 17 | -9.8202 | 1.5 | 1.61336 / 44.49 | element 11, patent surface 6 |
| 18 | -110.5711 | 1.5 | air | patent surface 5 |
| 19 | 15.4123 | 1.7157 | 1.43875 / 94.93 | element 12, patent surface 4 |
| 20 | -19.1818 | 0.144 | air | patent surface 3 |
| 21 | 3.0451 | 3.3854 | 1.755 / 52.32 | element 13, patent surface 2 |
| 22 | 2.4507 | 0.4 | air | patent surface 1 |
| 23 | infinity | 0.17 | 1.523 / 58.7 | cover glass, assumed, see Notes, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.4 and magnification 40: not a property of the lens alone, because it depends on
  the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no cover glass. It is added here, 0.17 mm thick with an index of 1.523, because only
  with it the focus is at the printed working distance. No expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.005
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 26.5 and a magnification of 40.
