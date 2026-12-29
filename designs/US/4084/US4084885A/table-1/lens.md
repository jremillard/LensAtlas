# Microscope objective, 9 elements, 5 mm, NA 0.75

- lens: US4084885A/table-1
- source: US4084885A
- example: Table 1
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- numerical_aperture: 0.75
- half_field_deg: 3.6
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.5209.
- Half field: 3.6 degrees.
- Specimen: at the last surface, the front of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.41 | 1 | 1.58784 / 68.2 | element 1, patent surface 16 |
| 2 | -25 | 2 | 1.58406 / 37 | element 2, patent surface 15 |
| 3 | -11.86 | 9.8 | air | patent surface 14 |
| 4 | 38.54 | 1 | 1.7408 / 28.1 | element 3, patent surface 13 |
| 5 | 13.98 | 3 | 1.48043 / 81 | element 4, patent surface 12 |
| 6 | -42.52 | 0.2 | air | patent surface 11 |
| 7 | 10.75 | 6.2 | 1.48043 / 81 | element 5, patent surface 10 |
| 8 | -10.66 | 2 | 1.6965 / 36.4 | element 6, patent surface 9 |
| 9 | -247.5 | 0.22 | air | patent surface 8 |
| 10 | 12.57 | 4 | 1.73335 / 51.4 | element 7, patent surface 7 |
| 11 | -82.28 | 2 | 1.8051 / 25.5 | element 8, patent surface 6 |
| 12 | 200.2 | 0.6 | air | patent surface 5 |
| 13 | 2.611 | 3 | 1.58894 / 60.6 | element 9, patent surface 4 |
| 14 | 3.18 | 0.7 | air | patent surface 3 |
| 15 | infinity | 0.17 | 1.5265 | patent surface 2 |
| 16 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.51 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.51 | printed | printed distance to the specimen |
| fg1 | focal length of the lens group of surfaces 13 to 14 |  | 8.387 | mm | 0.0671 | printed | text or table |
| fg2 | focal length of the lens group of surfaces 10 to 12 |  | 18.394 | mm | 0.147 | printed | text or table |
| fg3 | focal length of the lens group of surfaces 7 to 9 |  | 32.884 | mm | 0.263 | printed | text or table |
| fg4 | focal length of the lens group of surfaces 4 to 6 |  | 83.622 | mm | 0.669 | printed | text or table |
| fg5 | focal length of the lens group of surfaces 1 to 3 |  | -71.481 | mm | 0.572 | printed | text or table |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses the opposite sign for its radii, so its numbers and those here have the same
  signs.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent writes it as 3° 60', read as a decimal number.
