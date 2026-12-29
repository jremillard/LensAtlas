# Microscope objective, 16 elements, 1.8 mm, NA 1.4

- lens: US6747804B2/numerical-example-2
- source: US6747804B2
- example: Numerical example 2
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens system for
microscope". It has 16 elements with spherical surfaces only. The focal length is 1.8 mm, the
numerical aperture on the side of the specimen 1.4. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.04.
- Field: image heights up to 0.1325.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6059 | 2.7188 | 1.73777 / 32.23 | element 1, patent surface 24 |
| 2 | 7.6346 | 3.4905 | 1.6779 / 55.34 | element 2, patent surface 23 |
| 3 | 2.5781 | 2.4894 | air | patent surface 22 |
| 4 | -1.9303 | 2.8474 | 1.741 / 52.64 | element 3, patent surface 21 |
| 5 | 29.6373 | 3.8192 | 1.43875 / 94.99 | element 4, patent surface 20 |
| 6 | -4.1449 | 0.0998 | air | patent surface 19 |
| 7 | -23.5004 | 0.7607 | 1.51633 / 64.15 | element 5, patent surface 18 |
| 8 | 6.3117 | 5.2361 | 1.43875 / 94.99 | element 6, patent surface 17 |
| 9 | -8.5944 | 0.1 | air | patent surface 16 |
| 10 | 140.3679 | 1.212 | 1.755 / 52.32 | element 7, patent surface 15 |
| 11 | 24.5755 | 4.092 | 1.43875 / 94.99 | element 8, patent surface 14 |
| 12 | -6.7987 | 1.312 | 1.755 / 52.32 | element 9, patent surface 13 |
| 13 | -20.1201 | 0.0996 | air | patent surface 12 |
| 14 | 27.4359 | 2.6776 | 1.43875 / 94.99 | element 10, patent surface 11 |
| 15 | -37.3858 | 0.1 | air | patent surface 10 |
| 16 | 10.0738 | 5.0349 | 1.43875 / 94.99 | element 11, patent surface 9 |
| 17 | -20.105 | 1.024 | 1.741 / 52.64 | element 12, patent surface 8 |
| 18 | 8.2962 | 4.9598 | 1.43875 / 94.99 | element 13, patent surface 7 |
| 19 | -11.9388 | 0.1 | air | patent surface 6 |
| 20 | 5.7417 | 3.6613 | 1.43875 / 94.99 | element 14, patent surface 5 |
| 21 | 41.4271 | 0.1 | air | patent surface 4 |
| 22 | 2.4571 | 2.805 | 1.755 / 52.32 | element 15, patent surface 3 |
| 23 | 1.566 | 0.5 | 1.51633 / 64.15 | element 16, patent surface 2 |
| 24 | infinity | 0.15 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 25 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 26.5 and a magnification of 100.
