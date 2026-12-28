# Microscope objective, 12 elements, 1.25 mm

- lens: US9488818B2/table-1
- source: US9488818B2
- example: Table 1 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: AI

## Description

A microscope objective by LEICA MICROSYSTEM CMS GMBH from the patent "Immersion objective for
microscopes and use thereof". It has 12 elements with spherical surfaces only. The focal length is
1.25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.53 | 1.62068 / 49.54 |  |
| 2 | infinity | 3.15 | 1.57098 / 70.93 | element 1 |
| 3 | -2.453 | 0.2 | air |  |
| 4 | 257.5265 | 3.5 | 1.43985 / 94.49 | element 2 |
| 5 | -7.7848 | 0.2 | air |  |
| 6 | 20.9134 | 1.2 | 1.80811 / 46.32 | element 3 |
| 7 | 9.6161 | 6 | 1.57098 / 70.93 | element 4 |
| 8 | -11.1549 | 0.25 | air |  |
| 9 | 35.6488 | 4 | 1.59447 / 67.97 | element 5 |
| 10 | -8.964 | 1.2 | 1.64133 / 42.2 | element 6 |
| 11 | -84.8967 | 0.2 | air |  |
| 12 | 15.8532 | 3.5 | 1.43985 / 94.49 | element 7 |
| 13 | -8.6799 | 1.2 | 1.88815 / 40.52 | element 8 |
| 14 | 219.3625 | 2.6 | air |  |
| 15 | 6.4431 | 3.5 | 1.43985 / 94.49 | element 9 |
| 16 | -49.9259 | 1.2 | 1.71616 / 53.61 | element 10 |
| 17 | 6.8144 | 11.4 | air |  |
| 18 | 7.5673 | 3.02 | 1.48914 / 70.22 | element 11 |
| 19 | 2.9981 | 1.63 | 1.7231 / 29.28 | element 12 |
| 20 | 3.4063 | -8.7749 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.006 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US09488818-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
