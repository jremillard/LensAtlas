# Microscope objective, 12 elements, 9 mm, NA 0.8

- lens: US7982961B2/table-3
- source: US7982961B2
- example: Table 3
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Dry-type microscope objective lens".
It has 12 elements with spherical surfaces only. The focal length is 9 mm, the numerical aperture on
the side of the specimen 0.8. The printed magnification is 20.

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
- Field: image heights up to 0.75.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0024 | 2.7963 | 1.74 / 28.3 | element 1, patent surface 21 |
| 2 | 15.7407 | 1.5001 | 1.48749 / 70.23 | element 2, patent surface 20 |
| 3 | 8.0524 | 6.0834 | air | patent surface 19 |
| 4 | -10.9067 | 2.6575 | 1.6134 / 44.27 | element 3, patent surface 18 |
| 5 | -80.3661 | 4.8881 | 1.497 / 81.54 | element 4, patent surface 17 |
| 6 | -26.1348 | 0.5 | air | patent surface 16 |
| 7 | 133.8761 | 6.3553 | 1.43875 / 94.93 | element 5, patent surface 15 |
| 8 | -10.937 | 1.5 | 1.63775 / 42.41 | element 6, patent surface 14 |
| 9 | -21.3045 | 1 | air | patent surface 13 |
| 10 | 21.5593 | 5.4413 | 1.43875 / 94.93 | element 7, patent surface 12 |
| 11 | -26.1015 | 1.5 | 1.63775 / 42.41 | element 8, patent surface 11 |
| 12 | 15.6541 | 6.489 | 1.497 / 81.54 | element 9, patent surface 10 |
| 13 | -30.2237 | 0.3 | air | patent surface 9 |
| 14 | 16.1325 | 3.1199 | 1.497 / 81.54 | element 10, patent surface 8 |
| 15 | 77.3158 | 0.3 | air | patent surface 7 |
| 16 | 9.2588 | 3.6699 | 1.56907 / 71.3 | element 11, patent surface 6 |
| 17 | 15.9503 | 0.2 | air | patent surface 5 |
| 18 | 11.1623 | 7.4753 | 1.883 / 40.76 | element 12, patent surface 4 |
| 19 | 6.1356 | 1.4134 | air | patent surface 3 |
| 20 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2, cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 30 and a magnification of 20.
