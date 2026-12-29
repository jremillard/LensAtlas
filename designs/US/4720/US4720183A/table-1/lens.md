# Eyepiece, 8 elements, 15.695 mm

- lens: US4720183A/table-1
- source: US4720183A
- example: Table 1 in text.md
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
minimal aberrations". It has 8 elements with spherical surfaces only. The focal length is 15.695 mm,
with an apparent half field of 45 degrees.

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
| 1 | -56.3118 | 3.39373 | 1.53996 / 59.71 | element 1 |
| 2 | 46.2614 | 4.1225 | air |  |
| 3 | -221.12 | 5.86885 | 1.84666 / 23.83 | element 2 |
| 4 | -33.9786 | 14.06033 | air |  |
| 5 | -23.38768 | 3.57986 | 1.62004 / 36.37 | element 3 |
| 6 | 83.8454 | 11.6589 | air |  |
| 7 | -26.7386 | 10.75047 | 1.62041 / 60.32 | element 4 |
| 8 | -23.4904 | 0.41 | air |  |
| 9 | -4353.465 | 12.4375 | 1.62041 / 60.32 | element 5 |
| 10 | -50.5861 | 24.826 | air |  |
| 11 | 57.4022 | 14.0534 | 1.62041 / 60.32 | element 6 |
| 12 | -104.509 | 0.41 | air |  |
| 13 | 25.6419 | 12.152 | 1.63854 / 55.42 | element 7 |
| 14 | -59.6482 | 1.294 | 1.80518 / 25.43 | element 8 |
| 15 | 46.1346 | 16.2116 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.695 | mm | 0.0628 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04720183-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 15.938. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 15.9379). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Stop: the pupil is at the observer's eye, about 16.4 behind surface 15 as printed in the patent.
  The lens is traced towards the eye with parallel light, so this place is not used.
- Field: the patent gives a half angle of 45 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Aperture: the patent gives F-number 7. It belongs to the pupil at the observer's eye. The lens is
  traced towards the eye with parallel light, so this value is not used.
