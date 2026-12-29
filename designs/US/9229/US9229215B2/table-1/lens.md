# Eyepiece, 11 elements, 10 mm

- lens: US9229215B2/table-1
- source: US9229215B2
- example: Table 1 in text.md
- type: eyepiece
- elements: 11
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

An eyepiece by Nikon Vision Co., Ltd. from the patent "Ocular lens and optical apparatus". It has 11
elements with spherical surfaces only. The focal length is 10 mm, with an apparent half field of 50
degrees.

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
| 1 | -86.74 | 0.9 | 1.51742 / 52.212 | element 1 |
| 2 | 31.95 | 0.23 | air |  |
| 3 | 15.52 | 8.2 | 1.8042 / 46.486 | element 2 |
| 4 | infinity | 1.6 | 1.7495 / 35.237 | element 3 |
| 5 | 10.27 | 3.17 | air |  |
| 6 | 53.87 | 3.1 | 1.80518 / 25.432 | element 4 |
| 7 | -19.63 | 0.9 | 1.497 / 81.609 | element 5 |
| 8 | infinity | 5.48 | air |  |
| 9 | -10.5 | 4.57 | 1.7725 / 49.615 | element 6 |
| 10 | -12.42 | 8.64 | air |  |
| 11 | -47.94 | 1.15 | 1.80518 / 25.432 | element 7 |
| 12 | 19.86 | 10.73 | 1.6516 / 58.597 | element 8 |
| 13 | -19.86 | 0.23 | air |  |
| 14 | 23.28 | 5.25 | 1.8042 / 46.486 | element 9 |
| 15 | -164.35 | 0.23 | air |  |
| 16 | 13.88 | 4.55 | 1.7725 / 49.615 | element 10 |
| 17 | 137 | 0.91 | 1.76182 / 26.517 | element 11 |
| 18 | 16.24 | 7.7977 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US09229215-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 6.62 behind surface 18 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Field: the patent gives a half angle of 50 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Aperture: the patent gives F-number 6. It belongs to the pupil at the observer's eye. The lens is
  traced towards the eye with parallel light, so this value is not used.
