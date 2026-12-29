# Microscope objective, 14 elements, 3 mm, NA 1.48

- lens: US7199938B2/embodiment-2
- source: US7199938B2
- example: Embodiment 2
- type: microscope objective
- elements: 14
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
microscope". It has 14 elements with spherical surfaces only. The focal length is 3 mm, the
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
| 1 | 13.483 | 2.9042 | 1.738 / 32.26 | element 1, patent surface 21 |
| 2 | -16.6902 | 5.8611 | 1.603 / 65.44 | element 2, patent surface 20 |
| 3 | 5.2834 | 4.6577 | air | patent surface 19 |
| 4 | -5.8307 | 1 | 1.673 / 38.15 | element 3, patent surface 18 |
| 5 | 8.0837 | 4.663 | 1.603 / 65.44 | element 4, patent surface 17 |
| 6 | -9.7467 | 0.6 | air | patent surface 16 |
| 7 | 120.5347 | 1.6894 | 1.43875 / 94.93 | element 5, patent surface 15 |
| 8 | -16.728 | 0.2 | air | patent surface 14 |
| 9 | 38.7752 | 1 | 1.63775 / 42.41 | element 6, patent surface 13 |
| 10 | 6.9608 | 6.5836 | 1.43875 / 94.93 | element 7, patent surface 12 |
| 11 | -10.7554 | 1 | 1.61336 / 44.49 | element 8, patent surface 11 |
| 12 | -20.1407 | 0.2 | air | patent surface 10 |
| 13 | 9.5708 | 5.4381 | 1.43875 / 94.93 | element 9, patent surface 9 |
| 14 | -63.6424 | 1 | 1.673 / 38.15 | element 10, patent surface 8 |
| 15 | 6.8647 | 5.8013 | 1.497 / 81.54 | element 11, patent surface 7 |
| 16 | -14.6612 | 0.2 | air | patent surface 6 |
| 17 | 11.8564 | 1.8 | 1.755 / 52.32 | element 12, patent surface 5 |
| 18 | infinity | 0.1 | air | patent surface 4 |
| 19 | 2.6321 | 2.6875 | 1.804 / 46.57 | element 13, patent surface 3 |
| 20 | 3.0948 | 0.8 | 1.51633 / 64.14 | element 14, patent surface 2 |
| 21 | infinity | 0.15 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 22 | infinity | 0.17 | 1.521 / 56 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |
| fg1 | focal length of lens group 1 of the patent, surfaces 19 to 20 |  | 3.92 | mm | 0.0314 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 17 to 18 |  | 15.7 | mm | 0.126 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 7 to 16 |  | 15.15 | mm | 0.121 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 4 to 6 |  | -27.7 | mm | 0.222 | printed | text or table, f4 or fG4 |
| fg5 | focal length of lens group 5 of the patent, surfaces 1 to 3 |  | -63.69 | mm | 0.51 | printed | text or table, f5 or fG5 |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 22 and a magnification of 60.
