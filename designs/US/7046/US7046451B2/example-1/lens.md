# Microscope objective, 15 elements, 3.33 mm

- lens: US7046451B2/example-1
- source: US7046451B2
- example: Example 1 in text.md
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 15 elements with spherical surfaces only. The focal length is 3.33 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.75 | 1.51823 / 58.9 | element 1 |
| 2 | -2.243 | 3.85 | 2.0033 / 28.3 | element 2 |
| 3 | -3.827 | 0.1 | air |  |
| 4 | -23.274 | 5 | 1.5924 / 68.3 | element 3 |
| 5 | -8.761 | 0.15 | air |  |
| 6 | -38.045 | 1 | 1.62004 / 36.3 | element 4 |
| 7 | 16.326 | 11 | 1.56907 / 71.3 | element 5 |
| 8 | -15.9 | 0.15 | air |  |
| 9 | 331.735 | 1 | 1.72047 / 34.7 | element 6 |
| 10 | 17 | 10.4 | 1.43385 / 95.2 | element 7 |
| 11 | -17.778 | 0.15 | air |  |
| 12 | 34.108 | 1 | 1.65412 / 39.7 | element 8 |
| 13 | 16.2 | 5.6 | 1.43385 / 95.2 | element 9 |
| 14 | -103.612 | 0.89 | air |  |
| 15 | 17 | 4.1 | 1.43385 / 95.2 | element 10 |
| 16 | -129.879 | 1 | 1.65412 / 39.7 | element 11 |
| 17 | 21.365 | 0.15 | air |  |
| 18 | 9.002 | 6.1 | 1.603 / 65.4 | element 12 |
| 19 | -48.082 | 2.65 | 1.804 / 46.6 | element 13 |
| 20 | 5.9 | 4.45 | air |  |
| 21 | -6.584 | 1 | 1.7725 / 49.6 | element 14 |
| 22 | 20.8 | 3.4 | 1.84666 / 23.8 | element 15 |
| 23 | -11.342 | -17.4257 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07046451-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 14: 0.89 here, 1.0352 there.
