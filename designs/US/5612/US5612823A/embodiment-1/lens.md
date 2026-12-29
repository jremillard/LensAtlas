# Eyepiece, 6 elements, 10 mm

- lens: US5612823A/embodiment-1
- source: US5612823A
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

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Wide-field eyepiece with inside focus".
It has 6 elements with spherical surfaces only. The focal length is 10 mm.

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
| 1 | -14.242 | 4.625 | 1.6727 / 32.1 | element 1 |
| 2 | -6.253 | 1.3 | 1.6228 / 57 | element 2 |
| 3 | 779.044 | 21.105 | air |  |
| 4 | -40.196 | 4.185 | 1.58913 / 61.2 | element 3 |
| 5 | -20.892 | 0.3 | air |  |
| 6 | 38.529 | 1.7 | 1.78472 / 25.7 | element 4 |
| 7 | 13.807 | 12.007 | 1.58913 / 61.2 | element 5 |
| 8 | -59.157 | 0.3 | air |  |
| 9 | 21.001 | 6.628 | 1.58913 / 61.2 | element 6 |
| 10 | -70.847 | 17.1681 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05612823-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the patent gives a half angle of 27.5 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Aperture: the patent gives F-number 5. It belongs to the pupil at the observer's eye, so it is not
  used either.
