# Eyepiece, 7 elements, 12 mm

- lens: US5638213A/embodiment-1
- source: US5638213A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 4.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Wide field eyepiece". It has 7 elements with
spherical surfaces only. The focal length is 12 mm, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 15.1 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.159 | 3.5 | 1.6204 / 60.1 | element 1 |
| 2 | -16.987 | 0.2 | air |  |
| 3 | 579.75 | 5.1 | 1.6204 / 60.1 | element 2 |
| 4 | -29.161 | 0.2 | air |  |
| 5 | 49.681 | 9 | 1.6204 / 60.1 | element 3 |
| 6 | -21.365 | 2 | 1.8052 / 25.3 | element 4 |
| 7 | -259.182 | 0.2 | air |  |
| 8 | 27.845 | 4.2 | 1.713 / 53.9 | element 5 |
| 9 | 101.559 | 23.206 | air |  |
| 10 | -169.503 | 1.5 | 1.5168 / 64.1 | element 6 |
| 11 | 13.04 | 2.5 | 1.7552 / 27.6 | element 7 |
| 12 | 20.994 | -12.7391 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05638213-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Aperture: the plots of the patent are labelled with this F-number.
