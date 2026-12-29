# Microscope objective, 13 elements, 4.5 mm, NA 0.9

- lens: US7158310B2/table-9
- source: US7158310B2
- example: Table 9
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
| 1 | 6.128 | 2.15 | 1.738 / 32.26 | element 1, patent surface 22 |
| 2 | 8.3897 | 2.6201 | air | patent surface 21 |
| 3 | infinity | 1 | 1.61336 / 44.49 | element 2, patent surface 20 |
| 4 | 4.7034 | 3.4508 | air | patent surface 19 |
| 5 | -6.1718 | 1 | 1.51633 / 64.14 | element 3, patent surface 18 |
| 6 | 7.5925 | 4.2897 | 1.43875 / 94.93 | element 4, patent surface 17 |
| 7 | -10.2 | 0.2546 | air | patent surface 16 |
| 8 | 29.6553 | 4.4434 | 1.43875 / 94.93 | element 5, patent surface 15 |
| 9 | -10.8403 | 1.5 | 1.61336 / 44.49 | element 6, patent surface 14 |
| 10 | -19.026 | 0.445 | air | patent surface 13 |
| 11 | 23.7385 | 4.5976 | 1.43875 / 94.93 | element 7, patent surface 12 |
| 12 | -213.8028 | 0.3034 | air | patent surface 11 |
| 13 | 11.0409 | 5.1206 | 1.43875 / 94.93 | element 8, patent surface 10 |
| 14 | -22.2287 | 1.65 | 1.61336 / 44.49 | element 9, patent surface 9 |
| 15 | infinity | 0.7549 | air | patent surface 8 |
| 16 | 12.4906 | 4.0803 | 1.43875 / 94.93 | element 10, patent surface 7 |
| 17 | -10.2384 | 1.5 | 1.61336 / 44.49 | element 11, patent surface 6 |
| 18 | 12.9699 | 1.5 | air | patent surface 5 |
| 19 | 7.4618 | 2.1594 | 1.43875 / 94.93 | element 12, patent surface 4 |
| 20 | -24.3523 | 0.144 | air | patent surface 3 |
| 21 | 3.1784 | 3.6194 | 1.755 / 52.32 | element 13, patent surface 2 |
| 22 | 2.7877 | 0.35 | air | patent surface 1 |
| 23 | infinity | 0.17 | 1.523 / 58.7 | cover glass, assumed, see Notes, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.35 and magnification 40: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no cover glass. It is added here, 0.17 mm thick with an index of 1.523, because only
  with it the focus is at the printed working distance. No expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.007
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 26.5 and a magnification of 40.
