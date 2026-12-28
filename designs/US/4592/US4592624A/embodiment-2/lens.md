# Microscope objective, 7 elements, 100 mm

- lens: US4592624A/embodiment-2
- source: US4592624A
- example: Embodiment 2 in text.md
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K.K. from the patent "Objective lens for microscope of low
magnification". It has 7 elements with spherical surfaces only. The focal length is 100 mm.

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
| 1 | 8.586 | 9.193 | 1.67025 / 57.6 | element 1 |
| 2 | 4.089 | 5.216 | 1.54814 / 45.9 | element 2 |
| 3 | -4.089 | 7.107 | 1.86994 / 39.8 | element 3 |
| 4 | 8.188 | 15.714 | air |  |
| 5 | -58.284 | 1.304 | 1.75692 / 31.7 | element 4 |
| 6 | 16.627 | 2.804 | 1.80518 / 25.4 | element 5 |
| 7 | 40.145 | 4.564 | 1.49782 / 82.3 | element 6 |
| 8 | -13.752 | 0.065 | air |  |
| 9 | 1049.405 | 2.347 | 1.49782 / 82.3 | element 7 |
| 10 | -31.03 | 9.9154 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04592624-2.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: radius of surface 2: 4.089 here, 4.08963 there; radius of
  surface 3: 4.089 here, 4.08963 there; index of surface 3: 1.86994 here, 1.883 there.
- The Zemax file is 0.77 times as large as the lens in the patent.
