# Eyepiece, 6 elements, 10 mm

- lens: US5751495A/table-1
- source: US5751495A
- example: Table 1 in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 3.76
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece lens". It has 6 elements with spherical
surfaces only. The focal length is 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8657.1 | 2.7 | 1.62 / 60.1 | element 1 |
| 2 | -14.6 | 0.1 | air |  |
| 3 | 39.9 | 0.6 | 1.805 / 25.5 | element 2 |
| 4 | 14.6 | 4.1 | 1.713 / 53.9 | element 3 |
| 5 | -27.5 | 0.1 | air |  |
| 6 | 11.6 | 5.2 | 1.62 / 60.1 | element 4 |
| 7 | -29.1 | 0.9 | 1.805 / 25.5 | element 5 |
| 8 | 29.1 | 1.1 | air |  |
| 9 | -63.3 | 0.6 | 1.62 / 60.1 | element 6 |
| 10 | 18.4 | 2.1904 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05751495-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the drawing shows the eye in front of surface 1, but the patent does not print its
  distance.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
