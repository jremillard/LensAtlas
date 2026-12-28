# Camera lens, 7 elements, 36.03 mm, f/3.9

- lens: US5546232A/embodiment-3
- source: US5546232A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.03
- f_number: 3.9
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Two-group zoom lens". It has 7
elements with spherical surfaces only. The focal length is 36.03 mm at f/3.9, with a half field of
32.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.54 | 1.65 | 1.7725 / 49.6 | element 1 |
| 2 | 16.866 | 6.51 | air |  |
| 3 | -103.932 | 1.6 | 1.8061 / 40.9 | element 2 |
| 4 | -518.96 | 0.1 | air |  |
| 5 | 22.598 | 2.77 | 1.80518 / 25.4 | element 3 |
| 6 | 31.345 | 27.99 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 47.904 | 3.21 | 1.6968 / 55.5 | element 4 |
| 9 | -47.904 | 0.1 | air |  |
| 10 | 15.447 | 4.81 | 1.51633 / 64.1 | element 5 |
| 11 | -43.109 | 5.61 | 1.834 / 37.2 | element 6 |
| 12 | 15.15 | 3.68 | air |  |
| 13 | -67.864 | 2.44 | 1.58267 / 46.4 | element 7 |
| 14 | -25.449 | 42.5938 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.03 | mm | 0.144 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005546232_Example03P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
