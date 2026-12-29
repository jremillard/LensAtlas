# Microscope objective, 8 elements, 45 mm, NA 0.16

- lens: US7158310B2/embodiment-3
- source: US7158310B2
- example: Embodiment 3
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.16
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens system for
microscope". It has 8 elements with spherical surfaces only. The focal length is 45 mm, the
numerical aperture on the side of the specimen 0.16. The printed magnification is 4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 3.312.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.2037 | 4.5524 | 1.43875 / 94.93 | element 1, patent surface 13 |
| 2 | -13.7643 | 1.7263 | 1.48749 / 70.23 | element 2, patent surface 12 |
| 3 | infinity | 0.1456 | air | patent surface 11 |
| 4 | 12.8532 | 4.8337 | 1.497 / 81.54 | element 3, patent surface 10 |
| 5 | -807.1999 | 0.3428 | air | patent surface 9 |
| 6 | 7.6436 | 3.2984 | 1.43875 / 94.93 | element 4, patent surface 8 |
| 7 | 29.6562 | 1.7813 | 1.741 / 52.64 | element 5, patent surface 7 |
| 8 | 4.747 | 5.0716 | air | patent surface 6 |
| 9 | -8.4888 | 1.4344 | 1.741 / 52.64 | element 6, patent surface 5 |
| 10 | 9.747 | 8.0632 | 1.497 / 81.54 | element 7, patent surface 4 |
| 11 | -15.3969 | 0.97 | air | patent surface 3 |
| 12 | 24.8478 | 2.4262 | 1.51633 / 64.14 | element 8, patent surface 2 |
| 13 | -15.4116 | 13.074 | air | patent surface 1 |
| 14 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.45 | printed | printed magnification 4, with a tube lens of f = 180 mm, which the patent names |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0225 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 26.5 and a magnification of 4.
