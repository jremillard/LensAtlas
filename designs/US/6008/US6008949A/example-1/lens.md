# Eyepiece, 6 elements, 25 mm

- lens: US6008949A/example-1
- source: US6008949A
- example: Example 1 in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Canon Kabushiki Kaisha from the patent "Eyepiece lens". It has 6 elements with
spherical surfaces only. The focal length is 25 mm, with an apparent half field of 27.5 degrees.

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
| 1 | -102.02 | 3.92 | 1.834 / 37.2 | element 1 |
| 2 | -32 | 8.5 | air |  |
| 3 | -15.5 | 1.8 | 1.62004 / 36.3 | element 2 |
| 4 | 2199.12 | 0.82 | air |  |
| 5 | -139.43 | 7.86 | 1.713 / 53.8 | element 3 |
| 6 | -20.32 | 0.2 | air |  |
| 7 | 35.37 | 4.57 | 1.7725 / 49.6 | element 4 |
| 8 | 344.79 | 0.2 | air |  |
| 9 | 19.15 | 1.5 | 1.84666 / 23.8 | element 5 |
| 10 | 11.1 | 5.4 | 1.713 / 53.8 | element 6 |
| 11 | 19.92 | 15.8207 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06008949-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 15 behind surface 11 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Aperture: the plots of the patent are labelled with a pupil diameter of 5. It is the pupil at the
  observer's eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Field: the patent gives a half angle of 27.5 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
