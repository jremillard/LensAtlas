# Eyepiece, 8 elements, 10 mm

- lens: US4747675A/table-2
- source: US4747675A
- example: Table 2 in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece from the patent "Ultra wide-angle eyepiece". It has 8 elements with spherical surfaces
only. The focal length is 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.94 | 0.94 | 1.6727 / 32.2 | element 1 |
| 2 | 17.67 | 6.38 | 1.6204 / 60.3 | element 2 |
| 3 | -12.94 | 0.44 | air |  |
| 4 | -58.39 | 3.63 | 1.6204 / 60.3 | element 3 |
| 5 | -22.15 | 0.44 | air |  |
| 6 | 73.57 | 9.57 | 1.6204 / 60.3 | element 4 |
| 7 | -17.67 | 1.38 | 1.7174 / 29.5 | element 5 |
| 8 | -58.39 | 0.44 | air |  |
| 9 | 27.95 | 6.82 | 1.6204 / 60.3 | element 6 |
| 10 | -73.57 | 22.84 | air |  |
| 11 | -14.09 | 1.88 | 1.7883 / 47.4 | element 7 |
| 12 | 33.63 | 6.88 | 1.7552 / 27.6 | element 8 |
| 13 | -46.46 | -15.5717 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04747675-2.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Aperture: the text calls the eyepieces well corrected for beams as fast as F/4.
