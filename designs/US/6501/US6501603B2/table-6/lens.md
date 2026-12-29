# Microscope objective, 18 elements, 1.8 mm, NA 1.4

- lens: US6501603B2/table-6
- source: US6501603B2
- example: Table 6
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens". It
has 18 elements with spherical surfaces only. The focal length is 1.8 mm, the numerical aperture on
the side of the specimen 1.4. The printed magnification is 100. It is an immersion objective.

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
| 1 | 6.1432 | 2.0815 | 1.74 / 31.71 | element 1, patent surface 28 |
| 2 | -25.6852 | 2.7364 | 1.58313 / 59.38 | element 2, patent surface 27 |
| 3 | 3.3003 | 1.7 | air | patent surface 26 |
| 4 | -3.4169 | 1.1608 | 1.6445 / 40.82 | element 3, patent surface 25 |
| 5 | 35.4066 | 5.3014 | 1.43875 / 94.99 | element 4, patent surface 24 |
| 6 | -18.5765 | 0.1 | air | patent surface 23 |
| 7 | -31.3695 | 2 | 1.43875 / 94.99 | element 5, patent surface 22 |
| 8 | -6.9152 | 0.1 | air | patent surface 21 |
| 9 | 59.3093 | 3 | 1.56907 / 71.3 | element 6, patent surface 20 |
| 10 | -4.4863 | 2.3354 | 1.52944 / 51.72 | element 7, patent surface 19 |
| 11 | 8.0724 | 1.9 | air | patent surface 18 |
| 12 | -10.3437 | 2.5528 | 1.52944 / 51.72 | element 8, patent surface 17 |
| 13 | 9.836 | 2.4489 | 1.497 / 81.54 | element 9, patent surface 16 |
| 14 | -12.8901 | 0.14 | air | patent surface 15 |
| 15 | 31.573 | 6.8471 | 1.497 / 81.54 | element 10, patent surface 14 |
| 16 | -5.3255 | 1.5345 | 1.6445 / 40.82 | element 11, patent surface 13 |
| 17 | -39.3953 | 0.2 | air | patent surface 12 |
| 18 | 15.3028 | 5.3317 | 1.43875 / 94.99 | element 12, patent surface 11 |
| 19 | -10.9749 | 1.3099 | 1.6134 / 43.84 | element 13, patent surface 10 |
| 20 | 13.6649 | 6.5 | 1.497 / 81.61 | element 14, patent surface 9 |
| 21 | -12.811 | 0.1 | air | patent surface 8 |
| 22 | 16.5586 | 2.5 | 1.497 / 81.54 | element 15, patent surface 7 |
| 23 | 236.7024 | 0.14 | air | patent surface 6 |
| 24 | 10.5617 | 2.8793 | 1.56907 / 71.3 | element 16, patent surface 5 |
| 25 | 20.3414 | 0.14 | air | patent surface 4 |
| 26 | 4.1722 | 5.5029 | 1.883 / 40.78 | element 17, patent surface 3 |
| 27 | 1.9941 | 0.25 | 1.51633 / 64.15 | element 18, patent surface 2 |
| 28 | infinity | 0.14 | 1.515 / 43.1 | patent surface 1, immersion oil |
| 29 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  100, and the light is traced backwards here.
