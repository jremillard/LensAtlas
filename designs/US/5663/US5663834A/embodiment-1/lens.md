# Eyepiece, 7 elements, 22.05 mm

- lens: US5663834A/embodiment-1
- source: US5663834A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.05
- f_number: 4.5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Fuji Photo Optical Co. Ltd. from the patent "Eyepiece zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 22.05 mm, with a half field of 20
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -184.93 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 31.22 | 7.11 | 1.58913 / 61.2 | element 2 |
| 3 | -18.73 | 28.84 | air |  |
| 4 | 73.98 | 5.05 | 1.58913 / 61.2 | element 3 |
| 5 | -38 | 2 | 1.80518 / 25.4 | element 4 |
| 6 | -48 | 0.5 | air |  |
| 7 | 38.56 | 4.94 | 1.58913 / 61.2 | element 5 |
| 8 | -263.19 | 9.05 | air |  |
| 9 | -59.2 | 1.5 | 1.5168 / 64.2 | element 6 |
| 10 | 10.42 | 6.01 | 1.80518 / 25.4 | element 7 |
| 11 | 13.33 | -5.3256 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.05 | mm | 0.0882 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05663834-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Aperture: the plots of the patent are labelled with this F-number.
