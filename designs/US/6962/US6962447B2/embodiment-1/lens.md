# Eyepiece, 3 elements, 47.62 to 60.75 mm

- lens: US6962447B2/embodiment-1
- source: US6962447B2
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 47.62 to 60.75
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Corporation from the patent "Camera provided with eyepiece". It has 3
elements with spherical surfaces only. The focal length is 47.62 to 60.75 mm. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 47.62 | not given | not given | 1 | 4.073 | 27.5606 |
| 2 | 50 | not given | not given | 1.655 | 3.417 | 29.8109 |
| 3 | 60.75 | not given | not given | 4.073 | 1 | 39.9094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 82.4 | 1.51633 / 64.14 |  |
| 2 | infinity | 9 | air |  |
| 3 | 69.592 | 4.95 | 1.62041 / 60.29 | element 1 |
| 4 | -48.494 | d4 | air |  |
| 5 | 21.408 | 5.07 | 1.7725 / 49.6 | element 2 |
| 6 | 51.041 | d6 | air |  |
| 7 | -436.87 | 1.5 | 1.80518 / 25.42 | element 3 |
| 8 | 21.601 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 47.62 | mm | 0.19 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 60.75 | mm | 0.243 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06962447-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Aperture: the plots of the patent are labelled with a pupil diameter of 8 and an image height of
  10.94. It is the pupil at the observer's eye. The lens is traced towards the eye with parallel
  light, so this value is not used.
