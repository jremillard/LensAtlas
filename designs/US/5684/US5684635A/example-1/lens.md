# Eyepiece, 8 elements, 16.7 mm

- lens: US5684635A/example-1
- source: US5684635A
- example: Example 1 in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Canon Kabushiki Kaisha from the patent "Eyepiece lens of wide visual field". It has 8
elements with spherical surfaces only. The focal length is 16.7 mm, with an apparent half field of
40 degrees.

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
| 1 | 48.964 | 2 | 1.51742 / 52.4 | element 1 |
| 2 | 18.727 | 7.55 | air |  |
| 3 | -45.353 | 13.65 | 1.713 / 53.8 | element 2 |
| 4 | -20.641 | 3.85 | air |  |
| 5 | -19.165 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | 272.02 | 16.45 | 1.713 / 53.8 | element 4 |
| 7 | -26.859 | 0.2 | air |  |
| 8 | 267.389 | 6.2 | 1.6968 / 55.5 | element 5 |
| 9 | -86.144 | 0.2 | air |  |
| 10 | 44.066 | 5.55 | 1.6968 / 55.5 | element 6 |
| 11 | 126.573 | 0.2 | air |  |
| 12 | 34.141 | 2 | 1.84666 / 23.8 | element 7 |
| 13 | 16.443 | 10 | 1.7725 / 49.6 | element 8 |
| 14 | 52.555 | 17.7981 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.7 | mm | 0.0668 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05684635-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 15 behind surface 14 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Aperture: the plots of the patent are labelled with a pupil diameter of 3.3. It is the pupil at
  the observer's eye. The lens is traced towards the eye with parallel light, so this value is not
  used.
- Field: the patent gives a half angle of 40 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
