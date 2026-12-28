# Microscope objective, 16 elements, 3.33 mm

- lens: US6519092B2/embodiment-1
- source: US6519092B2
- example: Embodiment 1 in text.md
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

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 16 elements with spherical surfaces only. The focal length is 3.33 mm.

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
| 1 | infinity | 0.65 | 1.51823 / 58.9 | element 1 |
| 2 | -1.332 | 3.6 | 2.02204 / 29.06 | element 2 |
| 3 | -3.716 | 0.1 | air |  |
| 4 | -13.716 | 3.75 | 1.56907 / 71.3 | element 3 |
| 5 | -7.247 | 0.1 | air |  |
| 6 | -27.891 | 1 | 1.60342 / 38.03 | element 4 |
| 7 | 34.23 | 6.8 | 1.56907 / 71.3 | element 5 |
| 8 | -13.453 | 0.15 | air |  |
| 9 | -84.754 | 1 | 1.61266 / 44.41 | element 6 |
| 10 | 20.048 | 9.4 | 1.43385 / 95.25 | element 7 |
| 11 | -16.266 | 0.15 | air |  |
| 12 | 47.671 | 1.1 | 1.61266 / 44.41 | element 8 |
| 13 | 14.802 | 8 | 1.43385 / 95.25 | element 9 |
| 14 | -28.664 | 0.1 | air |  |
| 15 | 18.671 | 1.6 | 1.61266 / 44.41 | element 10 |
| 16 | 11.816 | 6.3 | 1.43385 / 95.25 | element 11 |
| 17 | -48.478 | 1 | 1.52682 / 51.35 | element 12 |
| 18 | 25.246 | 0.15 | air |  |
| 19 | 8.784 | 5.2 | 1.56907 / 71.3 | element 13 |
| 20 | -238.404 | 5 | 1.8044 / 39.59 | element 14 |
| 21 | 4.823 | 3.4 | air |  |
| 22 | -4.801 | 2.6 | 1.8044 / 39.59 | element 15 |
| 23 | -204.674 | 3 | 1.80518 / 25.46 | element 16 |
| 24 | -8.172 | -18.9586 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US06519092-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: index of surface 17: 1.52682 here, 1.52346 there.
- The text prints the radius of surface 22 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
