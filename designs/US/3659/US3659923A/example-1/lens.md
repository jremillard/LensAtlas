# Microscope objective, 9 elements, 1.82 mm

- lens: US3659923A/example-1
- source: US3659923A
- example: Example 1, page 3 of the PDF
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by American Optical Corporation from the patent "SIX COMPONENT 100X
MICROSCOPE OBJECTIVE". It has 9 elements with spherical surfaces only. The focal length is 1.82 mm.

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
| 1 | infinity | 2.75 | 1.517 / 64.5 | element 1 |
| 2 | -2.155 | 0.02 | air |  |
| 3 | -5.277 | 1.85 | 1.6055 / 43.93 | element 2 |
| 4 | -3.678 | 0.02 | air |  |
| 5 | -13.14 | 1.98 | 1.6055 / 43.93 | element 3 |
| 6 | -8.166 | 0.3 | air |  |
| 7 | 13.14 | 1.2 | 1.80491 / 25.43 | element 4 |
| 8 | 7.981 | 5.19 | 1.48651 / 84.47 | element 5 |
| 9 | -9.862 | 0.05 | air |  |
| 10 | 14.18 | 1.2 | 1.80491 / 25.43 | element 6 |
| 11 | 5.229 | 5.346 | 1.48651 / 84.47 | element 7 |
| 12 | 72.3 | 13.289 | air |  |
| 13 | infinity | 2.134 | 1.75496 / 27.58 | element 8 |
| 14 | -5.45 | 1.807 | 1.61328 / 44.3 | element 9 |
| 15 | 8.616 | -10.859 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03659923-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
