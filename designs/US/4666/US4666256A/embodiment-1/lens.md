# Microscope objective, 12 elements, 1 mm

- lens: US4666256A/embodiment-1
- source: US4666256A
- example: Embodiment 1 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Nippon Kogaku K. K. from the patent "Microscope objective lens". It has 12
elements with spherical surfaces only. The focal length is 1 mm.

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
| 1 | -2.831 | 0.9475 | 1.713 / 54 | element 1 |
| 2 | -1.9995 | 0.00758 | air |  |
| 3 | 24.7522 | 0.8527 | 1.49782 / 82.3 | element 2 |
| 4 | -4.5072 | 0.0379 | air |  |
| 5 | 5.6203 | 0.5685 | 1.75692 / 31.7 | element 3 |
| 6 | 3.6523 | 2.0465 | 1.43388 / 95.6 | element 4 |
| 7 | -6.4804 | 1.2128 | air |  |
| 8 | 6.5565 | 0.2842 | 1.6968 / 55.6 | element 5 |
| 9 | 2.8716 | 1.8191 | 1.43388 / 95.6 | element 6 |
| 10 | -2.8716 | 0.3411 | 1.62041 / 60.3 | element 7 |
| 11 | -15.9184 | 1.7812 | air |  |
| 12 | 2.5017 | 0.9664 | 1.49782 / 82.3 | element 8 |
| 13 | -142.5109 | 0.2274 | 1.71736 / 29.5 | element 9 |
| 14 | 1.5694 | 0.9475 | 1.713 / 54 | element 10 |
| 15 | 3.0702 | 2.975 | air |  |
| 16 | -1.4057 | 1.082 | 1.713 / 54 | element 11 |
| 17 | 1.7331 | 0.758 | 1.72825 / 28.3 | element 12 |
| 18 | -3.8671 | -5.1226 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US04666256-1.zmx` from the page
  [microscopes](https://www.lens-designs.com/microscopes) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 2: 0.00758 here, 0.0757954 there.
