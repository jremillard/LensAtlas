# Microscope objective, 10 elements, 2 mm, NA 1.25

- lens: US5886827A/embodiment-1
- source: US5886827A
- example: Embodiment 1
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 1.25
- half_field_deg: 1.24
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens with
separated lens groups". It has 10 elements with spherical surfaces only. The focal length is 2 mm,
the numerical aperture on the side of the specimen 1.25. It is an immersion objective. The printed
magnification is 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.9999.
- Half field: 1.24 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.243 | 0.65 | 1.6129 / 37 | element 1 |
| 2 | 9.153 | 10.384 | air |  |
| 3 | -84.45 | 7 | 1.8607 / 23 | element 2 |
| 4 | -17.22 | 15.615 | air |  |
| 5 | 15.106 | 4.65 | 1.4339 / 95.2 | element 3 |
| 6 | -109.01 | 1.15 | 1.6716 / 38.8 | element 4 |
| 7 | 11.424 | 6.4 | 1.4339 / 95.2 | element 5 |
| 8 | -22.31 | 0.1 | air |  |
| 9 | 23.312 | 1.25 | 1.8607 / 23.01 | element 6 |
| 10 | 9.334 | 4.25 | 1.4342 / 95 | element 7 |
| 11 | 117.99 | 1.445 | air |  |
| 12 | 12 | 2.65 | 1.5691 / 71.3 | element 8 |
| 13 | 22.68 | 0.1 | air |  |
| 14 | 6.454 | 2.9 | 1.5691 / 71.3 | element 9 |
| 15 | 9.491 | 0.1 | air |  |
| 16 | 3.454 | 5.045 | 1.5932 / 67.9 | element 10 |
| 17 | infinity | 0.21 | 1.515 / 43.1 | immersion oil |
| 18 | infinity | 0.17 | 1.5222 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.51 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the specimen |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 2 is printed as -9.153, but the text calls the first lens biconcave. With +9.153 the table
  gives the printed focal length exactly, so the minus sign is taken as a misprint.
- The patent prints no index for the immersion oil. 1.515 and the Abbe number 43.1 are usual values.
  The cover glass is as printed.
- The Abbe number of element 4 is printed as -38.8. 38.8 is meant.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Stop: the drawing has it between the lens groups I and II.
- Field: the plots of the patent are labelled up to this angle.
