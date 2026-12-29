# Microscope objective, 12 elements, 8.99 mm, NA 0.95

- lens: US7982961B2/embodiment-2
- source: US7982961B2
- example: Embodiment 2
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.99
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Dry-type microscope objective lens".
It has 12 elements with spherical surfaces only. The focal length is 8.99 mm, the numerical aperture
on the side of the specimen 0.95. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 17.081.
- Field: image heights up to 0.625.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7872 | 3.6028 | 1.738 / 32.26 | element 1, patent surface 21 |
| 2 | 30.8886 | 1.0053 | 1.618 / 63.33 | element 2, patent surface 20 |
| 3 | 9.0745 | 5 | air | patent surface 19 |
| 4 | -17.2984 | 1.6702 | 1.51633 / 64.14 | element 3, patent surface 18 |
| 5 | 72.449 | 2 | air | patent surface 17 |
| 6 | -121.7083 | 4.5611 | 1.43875 / 94.93 | element 4, patent surface 16 |
| 7 | -10.5534 | 2 | 1.63775 / 42.41 | element 5, patent surface 15 |
| 8 | -24.4445 | 1 | air | patent surface 14 |
| 9 | 48.7196 | 11.2828 | 1.43875 / 94.93 | element 6, patent surface 13 |
| 10 | -10.8195 | 1.0715 | 1.63775 / 42.41 | element 7, patent surface 12 |
| 11 | -27.7141 | 0.1266 | air | patent surface 11 |
| 12 | 24.9665 | 8.2035 | 1.43875 / 94.93 | element 8, patent surface 10 |
| 13 | -25.2233 | 2 | 1.63775 / 42.41 | element 9, patent surface 9 |
| 14 | 19.6992 | 10.4025 | 1.497 / 81.54 | element 10, patent surface 8 |
| 15 | -23.756 | 0.1 | air | patent surface 7 |
| 16 | 19.5161 | 4.1424 | 1.56907 / 71.3 | element 11, patent surface 6 |
| 17 | 104.8848 | 0.1 | air | patent surface 5 |
| 18 | 8.5877 | 11.3905 | 1.6779 / 55.34 | element 12, patent surface 4 |
| 19 | 5.4333 | 1.001 | air | patent surface 3 |
| 20 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2, cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.99 | mm | 0.036 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 25 and a magnification of 20.
