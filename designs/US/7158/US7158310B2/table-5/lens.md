# Microscope objective, 9 elements, 18 mm, NA 0.4

- lens: US7158310B2/table-5
- source: US7158310B2
- example: Table 5
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens system for
microscope". It has 9 elements with spherical surfaces only. The focal length is 18 mm, the
numerical aperture on the side of the specimen 0.4. The printed magnification is 10.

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
- Field: image heights up to 1.325.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.1112 | 3.238 | 1.497 / 81.54 | element 1, patent surface 15 |
| 2 | infinity | 0.13 | air | patent surface 14 |
| 3 | 10.794 | 4.0903 | 1.43875 / 94.93 | element 2, patent surface 13 |
| 4 | -116.2141 | 3.5673 | 1.51633 / 64.14 | element 3, patent surface 12 |
| 5 | 5.4188 | 5.511 | air | patent surface 11 |
| 6 | -7.4855 | 1.8214 | 1.55836 / 54.01 | element 4, patent surface 10 |
| 7 | 10.9268 | 3.6935 | 1.43875 / 94.93 | element 5, patent surface 9 |
| 8 | -9.3475 | 5.4744 | air | patent surface 8 |
| 9 | infinity | 3.6235 | 1.43875 / 94.93 | element 6, patent surface 7 |
| 10 | -11.1707 | 1.11 | air | patent surface 6 |
| 11 | 18.9259 | 4.1851 | 1.56907 / 71.3 | element 7, patent surface 5 |
| 12 | -177.085 | 0.2125 | air | patent surface 4 |
| 13 | 7.1299 | 3.0905 | 1.497 / 81.54 | element 8, patent surface 3 |
| 14 | -71.8587 | 2.982 | 1.673 / 38.15 | element 9, patent surface 2 |
| 15 | 5.9965 | 3.949 | air | patent surface 1 |
| 16 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.009 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 26.5 and a magnification of 10.
