# Eyepiece, 3 elements, 13.33 mm

- lens: US6809875B2/embodiment-1
- source: US6809875B2
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.33
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Corporation from the patent "Eyepiece optical system". It has 3 elements with
spherical surfaces only. The focal length is 13.33 mm.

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
| 1 | -8.5423 | 2.1536 | 1.58874 / 30.49 | element 1 |
| 2 | -13.4846 | 0.5259 | air |  |
| 3 | 38.485 | 3.4437 | 1.49445 / 57.66 | element 2 |
| 4 | -7.545 | 1.5645 | air |  |
| 5 | 203.3223 | 18.5223 | 1.49445 / 57.66 | element 3 |
| 6 | -13.2403 | 2.1664 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.33 | mm | 0.0533 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06809875-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
