# Microscope objective, 9 elements, 5 mm, NA 0.75

- lens: US4084885A/table-2
- source: US4084885A
- example: Table 2
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- numerical_aperture: 0.75
- half_field_deg: 2.867
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Societe d'Optique, Precision Electronique et Mecanique - SOPELEM from the
patent "Microscope objective". It has 9 elements with spherical surfaces only. The focal length is 5
mm, the numerical aperture on the side of the specimen 0.75. The printed magnification is 40.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.4881.
- Half field: 2.867 degrees.
- Specimen: at the last surface, the front of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8 | 1 | 1.55232 / 63.4 | element 1, patent surface 16 |
| 2 | -43.55 | 2 | 1.54765 / 42.2 | element 2, patent surface 15 |
| 3 | -11.196 | 9.8 | air | patent surface 14 |
| 4 | 41.4 | 1 | 1.74098 / 28.1 | element 3, patent surface 13 |
| 5 | 16.807 | 3 | 1.43388 / 95.4 | element 4, patent surface 12 |
| 6 | -37.25 | 0.2 | air | patent surface 11 |
| 7 | 10.431 | 6.2 | 1.43388 / 95.4 | element 5, patent surface 10 |
| 8 | -10.897 | 2 | 1.69632 / 36.4 | element 6, patent surface 9 |
| 9 | -71.433 | 0.2 | air | patent surface 8 |
| 10 | 11.955 | 4 | 1.7337 / 51.1 | element 7, patent surface 7 |
| 11 | -33.982 | 2 | 1.8046 / 25.5 | element 8, patent surface 6 |
| 12 | 110.7 | 0.56 | air | patent surface 5 |
| 13 | 2.668 | 3 | 1.61484 / 51.1 | element 9, patent surface 4 |
| 14 | 2.999 | 0.4 | air | patent surface 3 |
| 15 | infinity | 0.17 | 1.52278 | patent surface 2 |
| 16 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.51 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.51 | printed | printed distance to the specimen |
| fg1 | focal length of the lens group of surfaces 13 to 14 |  | 8.833 | mm | 0.0707 | printed | text or table |
| fg2 | focal length of the lens group of surfaces 10 to 12 |  | 18.58 | mm | 0.149 | printed | text or table |
| fg3 | focal length of the lens group of surfaces 7 to 9 |  | 33.799 | mm | 0.27 | printed | text or table |
| fg4 | focal length of the lens group of surfaces 4 to 6 |  | 88.134 | mm | 0.705 | printed | text or table |
| fg5 | focal length of the lens group of surfaces 1 to 3 |  | -74.18 | mm | 0.593 | printed | text or table |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses the opposite sign for its radii, so its numbers and those here have the same
  signs.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent writes it as 2° 867', read as a decimal number.
