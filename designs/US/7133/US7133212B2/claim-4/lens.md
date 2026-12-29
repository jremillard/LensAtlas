# Immersion microscope objective, 10 elements, 2.61 mm, NA 1

- lens: US7133212B2/claim-4
- source: US7133212B2
- example: Claim 4
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.61
- numerical_aperture: 1
- wavelength_um: 0.5461
- reading: AI

## Description

An immersion microscope objective by Carl Zeiss Jena GmbH from the patent "Liquid immersion
microscope objective". It has 10 elements with spherical surfaces only. The focal length is 2.61 mm,
the numerical aperture on the side of the specimen 1. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.217.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9403 | 4.36 | 1.75453 / 35.1 | element 1, patent surface 16 |
| 2 | 2.8184 | 1.68 | air | patent surface 15 |
| 3 | -3.3497 | 11.99 | 1.82017 / 46.37 | element 2, patent surface 14 |
| 4 | -11.715 | 0.12 | air | patent surface 13 |
| 5 | 23.714 | 1.2 | 1.75453 / 35.1 | element 3, patent surface 12 |
| 6 | 7.1821 | 6.37 | 1.43496 / 94.64 | element 4, patent surface 11 |
| 7 | -5.8715 | 1.11 | 1.55099 / 45.47 | element 5, patent surface 10 |
| 8 | -13.626 | 0.26 | air | patent surface 9 |
| 9 | 14.749 | 3.92 | 1.43985 / 94.53 | element 6, patent surface 8 |
| 10 | -16.43 | 1.37 | 1.64132 / 42.2 | element 7, patent surface 7 |
| 11 | 11.465 | 6.02 | 1.43985 / 94.53 | element 8, patent surface 6 |
| 12 | -10.902 | 0.05 | air | patent surface 5 |
| 13 | 10.145 | 3.03 | 1.53019 / 76.58 | element 9, patent surface 4 |
| 14 | 52.33 | 0.1 | air | patent surface 3 |
| 15 | 5.0845 | 4.32 | 1.75453 / 35.1 | element 10, patent surface 2 |
| 16 | 8.9125 | 2 | 1.33 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.61 | mm | 0.0104 | printed | text |
| bf | paraxial focus from the last surface of the table |  | 2 | mm | 0.51 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
