# Zoom lens, 7 elements, 36 mm

- lens: US4074931A/example-1
- source: US4074931A
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 2.8
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Variable focal length lens
system". It has 7 elements with spherical surfaces only. The focal length is 36 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.498 | 1.98 | 1.816 / 46.8 | element 1 |
| 2 | 28.292 | 10.19 | air |  |
| 3 | -115.896 | 1.4 | 1.6968 / 56.5 | element 2 |
| 4 | 77.925 | 3.3 | air |  |
| 5 | 54.58 | 5.01 | 1.77551 / 37.8 | element 3 |
| 6 | -1879.35 | 45.989 | air |  |
| 7 | 54.2 | 4.99 | 1.6968 / 56.5 | element 4 |
| 8 | -159.222 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 35.335 | 6.49 | 1.816 / 46.8 | element 5 |
| 11 | 81.154 | 2.6 | air |  |
| 12 | -131.435 | 13.24 | 1.80518 / 25.4 | element 6 |
| 13 | 26.491 | 4.19 | air |  |
| 14 | 99.329 | 3.8 | 1.757 / 47.9 | element 7 |
| 15 | -48.129 | 44.8451 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004074931_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
