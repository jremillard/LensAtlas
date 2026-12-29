# Microscope objective, 11 elements, 5 mm, NA 0.9

- lens: US5920432A/table-5
- source: US5920432A
- example: Table 5
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens". It has 11
elements with spherical surfaces only. The focal length is 5 mm, the numerical aperture on the side
of the specimen 0.9. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.
- Field: image heights up to 0.2775.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.914 | 1.7 | 1.48749 / 70.41 | element 1, patent surface 17 |
| 2 | 10.834 | 2.8 | 1.60342 / 38.03 | element 2, patent surface 16 |
| 3 | -85.381 | 19.503 | air | patent surface 15 |
| 4 | 71.614 | 1.134 | 1.52682 / 51.35 | element 3, patent surface 14 |
| 5 | 14.316 | 7.6 | 1.43385 / 95.25 | element 4, patent surface 13 |
| 6 | -8.23 | 1.3 | 1.552 / 49.71 | element 5, patent surface 12 |
| 7 | -43.833 | 1.931 | air | patent surface 11 |
| 8 | 19.121 | 5.423 | 1.48563 / 85.2 | element 6, patent surface 10 |
| 9 | -18.045 | 1 | 1.552 / 49.71 | element 7, patent surface 9 |
| 10 | -139.821 | 0.2 | air | patent surface 8 |
| 11 | 10.58 | 6.5 | 1.43385 / 95.25 | element 8, patent surface 7 |
| 12 | -16.839 | 1.1 | 1.57501 / 41.42 | element 9, patent surface 6 |
| 13 | 99.348 | 0.2 | air | patent surface 5 |
| 14 | 7.748 | 2.727 | 1.56907 / 71.31 | element 10, patent surface 4 |
| 15 | 14.391 | 0.15 | air | patent surface 3 |
| 16 | 3.704 | 4.578 | 1.45874 / 67.72 | element 11, patent surface 2 |
| 17 | 3.752 | 0.55 | air | patent surface 1 |
| 18 | infinity | 0.17 | 1.52216 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 11.1, at a magnification of
  40, and the light is traced backwards here.
