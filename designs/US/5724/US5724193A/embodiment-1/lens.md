# Wide-angle lens, 9 elements, 16.79 mm, f/3.6

- lens: US5724193A/embodiment-1
- source: US5724193A
- example: Embodiment 1 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.79
- f_number: 3.6
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Super wide angle zoom
lens". It has 9 elements with spherical surfaces only. The focal length is 16.79 mm at f/3.6, with a
half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 16.68 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.3 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 13.8 | 9.86 | air |  |
| 3 | -60.9 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 29.592 | 0.1 | air |  |
| 5 | 23.707 | 9.98 | 1.7495 / 35.3 | element 3 |
| 6 | -17.287 | 4.22 | 1.8061 / 40.9 | element 4 |
| 7 | -87.167 | 17.38 | air |  |
| 8 | 54.3 | 2.45 | 1.64769 / 33.8 | element 5 |
| 9 | -54.3 | 0.1 | air |  |
| 10 | 22.91 | 4.48 | 1.48749 / 70.2 | element 6 |
| 11 | -18.81 | 6.54 | 1.834 / 37.2 | element 7 |
| 12 | -43.621 | 0.96 | air |  |
| 13 | 666.343 | 1.5 | 1.80518 / 25.4 | element 8 |
| 14 | 22.339 | 1.4 | air |  |
| 15 | 520.629 | 2.77 | 1.6516 / 58.5 | element 9 |
| 16 | -27.09 | 40.1291 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.79 | mm | 0.0672 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005724193_Example01P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
