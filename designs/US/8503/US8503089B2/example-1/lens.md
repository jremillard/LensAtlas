# Eyepiece, 10 elements, 12.5 mm

- lens: US8503089B2/example-1
- source: US8503089B2
- example: Example 1 in text.md
- type: eyepiece
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Vision Co., Ltd. from the patent "Ocular lens and optical apparatus including
ocular lens". It has 10 elements with spherical surfaces only. The focal length is 12.5 mm, with an
apparent half field of 50 degrees.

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
| 1 | 99 | 5 | 1.5168 / 64.103 | element 1 |
| 2 | 26.4 | 5 | 1.54814 / 45.793 | element 2 |
| 3 | 19.8 | 8 | air |  |
| 4 | -23.6 | 5.5 | 1.805182 / 25.346 | element 3 |
| 5 | -15.3 | 5 | 1.64 / 60.094 | element 4 |
| 6 | -50 | 20 | air |  |
| 7 | -745 | 12 | 1.72916 / 54.66 | element 5 |
| 8 | -70 | 35 | air |  |
| 9 | -300 | 8 | 1.72916 / 54.66 | element 6 |
| 10 | -72 | 0.5 | air |  |
| 11 | 200 | 16 | 1.64 / 60.094 | element 7 |
| 12 | -38.7 | 2.5 | 1.805182 / 25.346 | element 8 |
| 13 | -109 | 0.5 | air |  |
| 14 | 36.4 | 10 | 1.72916 / 54.66 | element 9 |
| 15 | 118 | 0.5 | air |  |
| 16 | 25 | 7.5 | 1.620409 / 60.14 | element 10 |
| 17 | 34 | 15.6309 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.5 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08503089-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 15.3 behind surface 17 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Aperture: the plots of the patent are labelled with F-number 6. It is the pupil at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Field: the patent gives a half angle of 50 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
