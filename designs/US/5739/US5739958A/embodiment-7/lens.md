# Microscope objective, 13 elements, 3 mm, NA 0.7

- lens: US5739958A/embodiment-7
- source: US5739958A
- example: Embodiment 7
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens
system with correction ring". It has 13 elements with spherical surfaces only. The focal length is 3
mm, the numerical aperture on the side of the specimen 0.7. The printed magnification is 60.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.2.
- Field: image heights up to 0.1833.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.2784 | 2 | 1.80518 / 25.43 | element 1, patent surface 20 |
| 2 | -4.389 | 1 | 1.6765 / 37.54 | element 2, patent surface 19 |
| 3 | 8.7565 | 3.5523 | air | patent surface 18 |
| 4 | -2.8095 | 3.1409 | 1.50847 / 60.83 | element 3, patent surface 17 |
| 5 | 8.3944 | 6.4526 | 1.497 / 81.61 | element 4, patent surface 16 |
| 6 | -7.033 | 0.2 | air | patent surface 15 |
| 7 | 23.3004 | 1 | 1.7865 / 50 | element 5, patent surface 14 |
| 8 | 9.4265 | 4.8 | 1.43875 / 94.97 | element 6, patent surface 13 |
| 9 | -10.6729 | 1.5 | air | patent surface 12 |
| 10 | -10.3141 | 1.1 | 1.6134 / 43.84 | element 7, patent surface 11 |
| 11 | -18.8671 | 1.985 | air | patent surface 10 |
| 12 | 15.8673 | 3.3 | 1.497 / 81.61 | element 8, patent surface 9 |
| 13 | -28.9861 | 1 | 1.6134 / 43.84 | element 9, patent surface 8 |
| 14 | 17.5712 | 2.7 | 1.43875 / 94.97 | element 10, patent surface 7 |
| 15 | -95.4796 | 2.4631 | air | patent surface 6 |
| 16 | 8.9897 | 4.5 | 1.43875 / 94.97 | element 11, patent surface 5 |
| 17 | -15.9784 | 1 | 1.6445 / 40.82 | element 12, patent surface 4 |
| 18 | -61.8844 | 0.2 | air | patent surface 3 |
| 19 | 5.4525 | 2.0003 | 1.7865 / 50 | element 13, patent surface 2 |
| 20 | 11.6223 | 3.28 | air | patent surface 1 |
| 21 | infinity | 1.2 | 1.59108 / 30.85 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.2 | mm | 0.051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 22 and a magnification of 60.
