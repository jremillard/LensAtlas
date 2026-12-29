# Microscope objective, 17 elements, 1.8 mm, NA 1.45

- lens: US6747804B2/numerical-example-1
- source: US6747804B2
- example: Numerical example 1
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.45
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens system for
microscope". It has 17 elements with spherical surfaces only. The focal length is 1.8 mm, the
numerical aperture on the side of the specimen 1.45. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.22.
- Field: image heights up to 0.1325.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8626 | 3.1866 | 1.72047 / 34.71 | element 1, patent surface 26 |
| 2 | 9.1177 | 4.301 | 1.617 / 62.8 | element 2, patent surface 25 |
| 3 | 3.1653 | 5.6898 | air | patent surface 24 |
| 4 | -2.1276 | 3.3711 | 1.755 / 52.32 | element 3, patent surface 23 |
| 5 | 134.2263 | 4.2874 | 1.43875 / 94.99 | element 4, patent surface 22 |
| 6 | -5.2275 | 0.365 | air | patent surface 21 |
| 7 | -19.48 | 0.9404 | 1.49831 / 65.03 | element 5, patent surface 20 |
| 8 | 11.5986 | 5.407 | 1.43875 / 94.99 | element 6, patent surface 19 |
| 9 | -9.3938 | 0.2 | air | patent surface 18 |
| 10 | 103.4152 | 0.8 | 1.755 / 52.32 | element 7, patent surface 17 |
| 11 | 15.808 | 5.8479 | 1.43875 / 94.99 | element 8, patent surface 16 |
| 12 | -8.6458 | 0.7954 | 1.755 / 52.32 | element 9, patent surface 15 |
| 13 | -25.0008 | 0.2 | air | patent surface 14 |
| 14 | 41.8986 | 3.0743 | 1.43875 / 94.99 | element 10, patent surface 13 |
| 15 | -20.1093 | 0.2 | air | patent surface 12 |
| 16 | 10.0117 | 5.6428 | 1.43875 / 94.99 | element 11, patent surface 11 |
| 17 | 61.2342 | 1.2964 | 1.741 / 52.64 | element 12, patent surface 10 |
| 18 | 6.833 | 5.8975 | 1.43875 / 94.99 | element 13, patent surface 9 |
| 19 | -24.2059 | 0.1205 | air | patent surface 8 |
| 20 | 6.7079 | 2.0521 | 1.497 / 81.54 | element 14, patent surface 7 |
| 21 | 11.5121 | 0.1321 | air | patent surface 6 |
| 22 | 8.396 | 1.6727 | 1.497 / 81.54 | element 15, patent surface 5 |
| 23 | 11.0234 | 0.2767 | air | patent surface 4 |
| 24 | 2.3778 | 2.7702 | 1.755 / 52.32 | element 16, patent surface 3 |
| 25 | 1.9022 | 0.5136 | 1.51633 / 64.15 | element 17, patent surface 2 |
| 26 | infinity | 0.15 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 27 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 7 to 25 |  | 6.701 | mm | 0.0536 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 4 to 6 |  | -7.817 | mm | 0.0625 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 3 |  | -87.065 | mm | 0.697 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 26.5 and a magnification of 100.
