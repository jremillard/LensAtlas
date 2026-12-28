# Microscope objective, 17 elements, 2 mm

- lens: US7046451B2/example-2
- source: US7046451B2
- example: Example 2 in text.md
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 17 elements with spherical surfaces only. The focal length is 2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.93 | 1.51742 / 52.3 | element 1 |
| 2 | -2.322 | 3.95 | 2.0033 / 28.3 | element 2 |
| 3 | -3.939 | 0.15 | air |  |
| 4 | -38.362 | 4.3 | 1.5924 / 68.3 | element 3 |
| 5 | -9.799 | 0.1 | air |  |
| 6 | 255.173 | 1 | 1.65412 / 39.7 | element 4, stop |
| 7 | 16.559 | 7.5 | 1.56907 / 71.3 | element 5 |
| 8 | -20.805 | 0.15 | air |  |
| 9 | 232.841 | 2.7 | 1.56907 / 71.3 | element 6 |
| 10 | -123.237 | 1 | 1.75692 / 31.6 | element 7 |
| 11 | 24.361 | 7.3 | 1.43385 / 95.2 | element 8 |
| 12 | -17.837 | 1.14 | air |  |
| 13 | 40.318 | 1 | 1.72047 / 34.7 | element 9 |
| 14 | 11.663 | 8.3 | 1.43385 / 95.2 | element 10 |
| 15 | -18.121 | 0.2 | air |  |
| 16 | 12.026 | 1.2 | 1.8044 / 39.6 | element 11 |
| 17 | 8.972 | 6 | 1.43385 / 95.2 | element 12 |
| 18 | -23.203 | 0.9 | 1.60311 / 60.6 | element 13 |
| 19 | 19.497 | 0.2 | air |  |
| 20 | 6.568 | 5 | 1.49782 / 82.5 | element 14 |
| 21 | -33.082 | 2.5 | 1.7725 / 49.6 | element 15 |
| 22 | 4.005 | 3 | air |  |
| 23 | -4.235 | 2 | 1.755 / 52.3 | element 16 |
| 24 | 8.775 | 3.3 | 1.84666 / 23.8 | element 17 |
| 25 | -10.282 | -14.3652 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07046451-2.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 12: 1.14 here, 1.39783 there; index
  of surface 23: 1.755 here, 1.7481 there.
