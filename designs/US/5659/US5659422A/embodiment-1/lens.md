# Eyepiece, 6 elements, 10 mm

- lens: US5659422A/embodiment-1
- source: US5659422A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece". It has 6 elements with spherical
surfaces only. The focal length is 10 mm, with an apparent half field of 27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.65 | 0.8 | 1.62 / 60.14 | element 1 |
| 2 | 74.16 | 0.85 | air |  |
| 3 | -50.67 | 0.8 | 1.755 / 27.61 | element 2 |
| 4 | 17.4 | 5.07 | 1.713 / 53.93 | element 3 |
| 5 | -12.75 | 0.11 | air |  |
| 6 | 40.03 | 3.47 | 1.713 / 53.93 | element 4 |
| 7 | -12.87 | 0.8 | 1.805 / 25.5 | element 5 |
| 8 | -42.89 | 0.11 | air |  |
| 9 | 11.78 | 2.67 | 1.62 / 60.14 | element 6 |
| 10 | 77.39 | 9.9586 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 9.9586 | mm | 0.0398 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05659422-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 10.7 behind surface 10 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Aperture: the plots of the patent are labelled up to F-number 3.6. It is the pupil at the
  observer's eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Field: the patent gives a half angle of 27 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
