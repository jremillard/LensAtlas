# Microscope objective, 15 elements, 3 mm, NA 1.48

- lens: US7199938B2/embodiment-3
- source: US7199938B2
- example: Embodiment 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.48
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion objective lens system for
microscope". It has 15 elements with spherical surfaces only. The focal length is 3 mm, the
numerical aperture on the side of the specimen 1.48. The printed magnification is 60. It is an
immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.88.
- Field: image heights up to 0.1833.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.2491 | 2.8326 | 1.738 / 32.26 | element 1, patent surface 23 |
| 2 | -13.7835 | 2.79 | 1.603 / 65.44 | element 2, patent surface 22 |
| 3 | 4.7658 | 4.095 | air | patent surface 21 |
| 4 | -8.9722 | 1 | 1.61336 / 44.49 | element 3, patent surface 20 |
| 5 | 101.6701 | 5.1442 | 1.43875 / 94.99 | element 4, patent surface 19 |
| 6 | -9.0969 | 0.2 | air | patent surface 18 |
| 7 | 18.7213 | 3.2446 | 1.43875 / 94.99 | element 5, patent surface 17 |
| 8 | -12.6163 | 1.1 | 1.673 / 38.15 | element 6, patent surface 16 |
| 9 | infinity | 0.2 | air | patent surface 15 |
| 10 | 24.7148 | 5.9316 | 1.43875 / 94.99 | element 7, patent surface 14 |
| 11 | -7.1356 | 1 | 1.63775 / 42.41 | element 8, patent surface 13 |
| 12 | -18.379 | 0.3 | air | patent surface 12 |
| 13 | 46.6847 | 3.1351 | 1.43875 / 94.99 | element 9, patent surface 11 |
| 14 | -12.3589 | 1 | 1.673 / 38.15 | element 10, patent surface 10 |
| 15 | 14.8866 | 6.3968 | 1.43875 / 94.93 | element 11, patent surface 9 |
| 16 | -10.853 | 0.1 | air | patent surface 8 |
| 17 | 21.9219 | 4.2475 | 1.43875 / 94.93 | element 12, patent surface 7 |
| 18 | -31.2166 | 0.2 | air | patent surface 6 |
| 19 | 7.3349 | 1.9 | 1.56907 / 71.3 | element 13, patent surface 5 |
| 20 | 14.6318 | 0.14 | air | patent surface 4 |
| 21 | 2.8215 | 3.13 | 1.7725 / 49.6 | element 14, patent surface 3 |
| 22 | 3.0558 | 0.7 | 1.51633 / 64.14 | element 15, patent surface 2 |
| 23 | infinity | 0.15 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 24 | infinity | 0.17 | 1.521 / 56 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 21 to 22 |  | 4.34 | mm | 0.0347 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 17 to 20 |  | 13.45 | mm | 0.108 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 7 to 16 |  | 25.95 | mm | 0.208 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 4 to 6 |  | -128.53 | mm | 1.03 | printed | text or table, f4 or fG4 |
| fg5 | focal length of lens group 5 of the patent, surfaces 1 to 3 |  | -44.9 | mm | 0.359 | printed | text or table, f5 or fG5 |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 22 and a magnification of 60.
