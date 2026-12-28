# Zoom lens, 11 elements, 85 mm, f/4.5

- lens: US3506337A/table-1
- source: US3506337A
- example: Table 1, page 5 of the PDF
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 4.5
- half_field_deg: 14.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens from the patent "VARIABLE FOCAL LENGTH LENS SYSTEM SUITABLE FOR 35 MM. CAMERAS". It has
11 elements with spherical surfaces only. The focal length is 85 mm at f/4.5, with a half field of
14.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3000 | 1.5 | 1.6668 / 33.1 | element 1 |
| 2 | 91.64 | 1.5 | air |  |
| 3 | 101.2 | 4.5 | 1.61405 / 55.1 | element 2 |
| 4 | 4545.063 | 0.1 | air |  |
| 5 | 102 | 5 | 1.6228 / 56.9 | element 3 |
| 6 | -746.474 | 2 | air |  |
| 7 | -145 | 1 | 1.51633 / 64.1 | element 4 |
| 8 | 127.275 | 2.5 | air |  |
| 9 | -350 | 1 | 1.64 / 60.2 | element 5 |
| 10 | 43.86 | 3 | 1.74077 / 27.7 | element 6 |
| 11 | 104.599 | 68.5 | air |  |
| 12 | -50 | 2 | 1.66446 / 35.9 | element 7 |
| 13 | -72.889 | 0.1 | air |  |
| 14 | 350 | 4 | 1.51633 / 64.1 | element 8 |
| 15 | -68.458 | 0.1 | air |  |
| 16 | 53 | 5.3 | 1.62041 / 60.3 | element 9 |
| 17 | -152.064 | 15 | air | stop |
| 18 | -45.2 | 2.5 | 1.64769 / 33.9 | element 10 |
| 19 | 53.698 | 18.5 | air |  |
| 20 | 1000 | 5 | 1.58913 / 61.2 | element 11 |
| 21 | -46.238 | 111.7386 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003506337_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- The text puts the stop between the ninth and the tenth lens, that is behind surface 17.
