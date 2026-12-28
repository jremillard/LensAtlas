# Microscope objective, 16 elements, 3.33 mm

- lens: US7889433B2/example-1
- source: US7889433B2
- example: Example 1 in text.md
- type: microscope objective
- elements: 16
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

A microscope objective by Nikon Corporation from the patent "Immersion type microscope objective
lens". It has 16 elements with spherical surfaces only. The focal length is 3.33 mm.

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
| 1 | -10 | 0.63 | 1.4585 / 67.8 | element 1 |
| 2 | -1.051 | 2.82 | 1.83481 / 42.7 | element 2 |
| 3 | -2.921 | 0.1 | air |  |
| 4 | -12.431 | 2.75 | 1.5924 / 68.3 | element 3 |
| 5 | -6.681 | 0.15 | air |  |
| 6 | -63.897 | 1 | 1.51742 / 52.4 | element 4 |
| 7 | 13.457 | 8.85 | 1.49782 / 82.5 | element 5 |
| 8 | -11.96 | 0.2 | air |  |
| 9 | -636.078 | 1 | 1.816 / 46.6 | element 6 |
| 10 | 17.16 | 9.05 | 1.43385 / 95.2 | element 7 |
| 11 | -13.417 | 0.2 | air |  |
| 12 | 17.111 | 1.2 | 1.755 / 52.3 | element 8 |
| 13 | 11.17 | 6.9 | 1.43385 / 95.2 | element 9 |
| 14 | -26.536 | 0.6 | air |  |
| 15 | 27.985 | 1.1 | 1.816 / 46.6 | element 10 |
| 16 | 20.792 | 4.5 | 1.43385 / 95.2 | element 11 |
| 17 | -13.585 | 1 | 1.816 / 46.6 | element 12 |
| 18 | 46.225 | 0.2 | air |  |
| 19 | 7.409 | 5.9 | 1.49782 / 82.5 | element 13 |
| 20 | -28.987 | 4.6 | 1.64 / 60.1 | element 14 |
| 21 | 3.708 | 2.9 | air |  |
| 22 | -4.496 | 4.4 | 1.603 / 65.4 | element 15 |
| 23 | 36.446 | 3.7 | 1.57501 / 41.5 | element 16 |
| 24 | -7.761 | -25.3412 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07889433-2.ZMX` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 3.3663. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 9: 1.816 here, 1.85025 there; index of
  surface 15: 1.816 here, 1.85025 there; index of surface 17: 1.816 here, 1.85025 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 3.36626). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
