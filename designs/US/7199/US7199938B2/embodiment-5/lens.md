# Microscope objective, 15 elements, 3 mm, NA 1.48

- lens: US7199938B2/embodiment-5
- source: US7199938B2
- example: Embodiment 5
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
| 1 | 37.0389 | 2 | 1.71736 / 29.52 | element 1, patent surface 23 |
| 2 | -68.0322 | 0.2 | air | patent surface 22 |
| 3 | 32.7452 | 1.8273 | 1.76182 / 26.52 | element 2, patent surface 21 |
| 4 | -18.2004 | 5.1244 | 1.603 / 65.44 | element 3, patent surface 20 |
| 5 | 5.3141 | 3.4411 | air | patent surface 19 |
| 6 | -4.8256 | 1 | 1.673 / 38.15 | element 4, patent surface 18 |
| 7 | 12.4876 | 4.4483 | 1.603 / 65.44 | element 5, patent surface 17 |
| 8 | -8.7883 | 0.6 | air | patent surface 16 |
| 9 | 57.8878 | 3.778 | 1.43875 / 94.93 | element 6, patent surface 15 |
| 10 | -13.0557 | 0.2 | air | patent surface 14 |
| 11 | 24.4287 | 1 | 1.7725 / 49.6 | element 7, patent surface 13 |
| 12 | 7.745 | 6.3342 | 1.43875 / 94.93 | element 8, patent surface 12 |
| 13 | -14.1749 | 1 | 1.61336 / 44.49 | element 9, patent surface 11 |
| 14 | -17.1629 | 0.2 | air | patent surface 10 |
| 15 | 9.0082 | 5.5975 | 1.43875 / 94.93 | element 10, patent surface 9 |
| 16 | -21.9651 | 1 | 1.738 / 32.26 | element 11, patent surface 8 |
| 17 | 7.0662 | 5.8105 | 1.497 / 81.54 | element 12, patent surface 7 |
| 18 | -15.9174 | 0.2 | air | patent surface 6 |
| 19 | 47.1096 | 1.8 | 1.883 / 40.76 | element 13, patent surface 5 |
| 20 | -21.7926 | 0.1 | air | patent surface 4 |
| 21 | 2.6944 | 2.5787 | 1.883 / 40.76 | element 14, patent surface 3 |
| 22 | 3.5871 | 0.8 | 1.51633 / 64.14 | element 15, patent surface 2 |
| 23 | infinity | 0.15 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 24 | infinity | 0.17 | 1.521 / 56 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 21 to 22 |  | 3.68 | mm | 0.0294 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 19 to 20 |  | 17.08 | mm | 0.137 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 9 to 18 |  | 13.97 | mm | 0.112 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 6 to 8 |  | -22.99 | mm | 0.184 | printed | text or table, f4 or fG4 |
| fg5 | focal length of lens group 5 of the patent, surfaces 1 to 5 |  | -45.58 | mm | 0.365 | printed | text or table, f5 or fG5 |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 22 and a magnification of 60.
