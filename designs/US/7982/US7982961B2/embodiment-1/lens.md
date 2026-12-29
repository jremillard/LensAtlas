# Microscope objective, 14 elements, 8.99 mm, NA 0.9

- lens: US7982961B2/embodiment-1
- source: US7982961B2
- example: Embodiment 1
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.99
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Dry-type microscope objective lens".
It has 14 elements with spherical surfaces only. The focal length is 8.99 mm, the numerical aperture
on the side of the specimen 0.9. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 16.182.
- Field: image heights up to 0.75.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0968 | 4.4853 | 1.72342 / 37.95 | element 1, patent surface 24 |
| 2 | -101.1055 | 1 | 1.618 / 63.33 | element 2, patent surface 23 |
| 3 | 9.5671 | 5 | air | patent surface 22 |
| 4 | -11.8879 | 3.6893 | 1.673 / 38.15 | element 3, patent surface 21 |
| 5 | -48.103 | 5.071 | 1.43875 / 94.93 | element 4, patent surface 20 |
| 6 | -43.4784 | 1 | air | patent surface 19 |
| 7 | 45.9999 | 4.0205 | 1.43875 / 94.93 | element 5, patent surface 18 |
| 8 | -34.826 | 2 | 1.63775 / 42.41 | element 6, patent surface 17 |
| 9 | -26.1185 | 1 | air | patent surface 16 |
| 10 | -69.0762 | 5.7901 | 1.43875 / 94.93 | element 7, patent surface 15 |
| 11 | -11.79 | 1.2435 | 1.63775 / 42.41 | element 8, patent surface 14 |
| 12 | -38.3576 | 0.1 | air | patent surface 13 |
| 13 | 16.7512 | 7.1229 | 1.43875 / 94.93 | element 9, patent surface 12 |
| 14 | -35.3625 | 2 | 1.63775 / 42.41 | element 10, patent surface 11 |
| 15 | 12.2819 | 6.17 | 1.497 / 81.54 | element 11, patent surface 10 |
| 16 | -357.0144 | 0.1 | air | patent surface 9 |
| 17 | 19.4119 | 2.8626 | 1.56907 / 71.3 | element 12, patent surface 8 |
| 18 | 133.0183 | 0.1 | air | patent surface 7 |
| 19 | 9.7426 | 4.0131 | 1.56907 / 71.3 | element 13, patent surface 6 |
| 20 | 14.85 | 0.0447 | air | patent surface 5 |
| 21 | 8.4262 | 7.6651 | 1.883 / 40.76 | element 14, patent surface 4 |
| 22 | 5.4934 | 1.0275 | air | patent surface 3 |
| 23 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2, cover glass, to the specimen |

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
- Field: the patent prints a field number of 30 and a magnification of 20.
