# Eyepiece, 8 elements, 15.695 mm

- lens: US4720183A/table-2
- source: US4720183A
- example: Table 2 in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.695
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Optical Systems Design, Inc. from the patent "Extreme wide angle eyepiece with
minimal aberrations". It has 8 elements with spherical surfaces only. The focal length is 15.695 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.0778 | 3.39 | 1.53172 / 48.76 | element 1 |
| 2 | 39.1137 | 4.25 | air |  |
| 3 | -178.1556 | 5.90193 | 1.84666 / 23.83 | element 2 |
| 4 | -32.29746 | 14.11468 | air |  |
| 5 | -20.4 | 14.99428 | 1.64769 / 33.85 | element 3 |
| 6 | 107.188 | 9.92191 | air |  |
| 7 | -34.4176 | 11.13354 | 1.62041 / 60.32 | element 4 |
| 8 | -24.3384 | 0.41 | air |  |
| 9 | 540 | 13.2895 | 1.62041 / 60.32 | element 5 |
| 10 | -80 | 21.859 | air |  |
| 11 | 67.6658 | 14.6877 | 1.62041 / 60.32 | element 6 |
| 12 | -92 | 0.41 | air |  |
| 13 | 28.174 | 12.9568 | 1.62041 / 60.32 | element 7 |
| 14 | -61.5188 | 1.29 | 1.84666 / 23.83 | element 8 |
| 15 | 80 | 17.969 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.695 | mm | 0.0628 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04720183-2.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the patent gives a half angle of 45 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Aperture: the patent gives F-number 7. It belongs to the pupil at the observer's eye, so it is not
  used either.
