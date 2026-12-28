# Projection lens, 4 elements, 356.41 mm

- lens: US4380374A/example-1
- source: US4380374A
- example: Example 1 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 356.41
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minnesota Mining &amp; Manufacturing Company from the patent "Variable focal
length projection lens for use on overhead projectors". It has 4 elements with spherical surfaces
only. The focal length is 356.41 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: the lens table does not say where it is.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -177 | 3 | 1.62 / 36.37 | element 1 |
| 2 | -319.49 | 1 | air |  |
| 3 | 135.23 | 13 | 1.5168 / 64.17 | element 2 |
| 4 | 2133.6 | 91 | air |  |
| 5 | 1200 | 12 | 1.5225 / 59.48 | element 3 |
| 6 | -127 | 1 | air |  |
| 7 | -184.2 | 3 | 1.5168 / 64.17 | element 4 |
| 8 | 616.6 | 285 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 356.41 | mm | 1.43 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 285 | mm | 1.14 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04380374-1.zmx` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 274.11). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d1 = 1.5225, 59.48; d3 = 1.5168, 64.17; d5 = 4, 191.81; d6 = 1, 105; d7 = 3, 90.
