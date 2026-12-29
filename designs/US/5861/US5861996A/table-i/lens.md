# Microscope objective, 12 elements, 3.33 mm, NA 0.85

- lens: US5861996A/table-i
- source: US5861996A
- example: Table I
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- numerical_aperture: 0.85
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens system for a
microscope". It has 12 elements with spherical surfaces only. The focal length is 3.33 mm, the
numerical aperture on the side of the specimen 0.85. The printed magnification is 60.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.661.
- Field: image heights up to 0.21.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.4 | 1.5 | 1.60311 / 60.64 | element 1, patent surface 19 |
| 2 | 5.99 | 3 | 1.60342 / 38.03 | element 2, patent surface 18 |
| 3 | -20.31 | 20 | air | patent surface 17 |
| 4 | -27.51 | 3 | 1.552 / 49.71 | element 3, patent surface 16 |
| 5 | 10.85 | 5.5 | 1.43388 / 95.57 | element 4, patent surface 15 |
| 6 | -13 | 0.1 | air | patent surface 14 |
| 7 | 227.92 | 4 | 1.50137 / 56.41 | element 5, patent surface 13 |
| 8 | -11.36 | 1.5 | 1.6968 / 55.6 | element 6, patent surface 12 |
| 9 | -101.56 | 2 | air | patent surface 11 |
| 10 | 17.9 | 5 | 1.43388 / 95.57 | element 7, patent surface 10 |
| 11 | -13.74 | 1 | 1.60342 / 38.03 | element 8, patent surface 9 |
| 12 | -282.79 | 0.1 | air | patent surface 8 |
| 13 | 12.45 | 6 | 1.49782 / 82.52 | element 9, patent surface 7 |
| 14 | -12.45 | 1 | 1.552 / 49.71 | element 10, patent surface 6 |
| 15 | 161.47 | 0.2 | air | patent surface 5 |
| 16 | 9.2 | 3 | 1.49782 / 82.52 | element 11, patent surface 4 |
| 17 | 40.42 | 0.2 | air | patent surface 3 |
| 18 | 3.9 | 4.75 | 1.60311 / 60.64 | element 12, patent surface 2 |
| 19 | 2.32 | 0.85 | air | patent surface 1 |
| 20 | infinity | 0.17 | 1.522 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 12.6, at a magnification of
  60, and the light is traced backwards here.
