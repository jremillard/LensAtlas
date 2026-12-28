# Camera lens, 16 elements, 81.62 mm, f/2.8

- lens: US5572276A/embodiment-5
- source: US5572276A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.62
- f_number: 2.8
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Inner focus type telephoto
zoom lens". It has 16 elements with spherical surfaces only. The focal length is 81.62 mm at f/2.8,
with a half field of 15.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 25. The lens table prints only the whole space. The Zemax file has the
  stop 7.5 behind surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.664 | 5.11 | 1.6968 / 55.5 | element 1 |
| 2 | 186.977 | 0.2 | air |  |
| 3 | 142.5 | 3 | 1.80518 / 25.4 | element 2 |
| 4 | 79.717 | 15.03 | air |  |
| 5 | 90.458 | 10.27 | 1.497 / 81.6 | element 3 |
| 6 | -800 | 0.2 | air |  |
| 7 | 93.5 | 8.38 | 1.497 / 81.6 | element 4 |
| 8 | 1751.974 | 2.82 | air |  |
| 9 | 1123.68 | 1.8 | 1.60311 / 60.7 | element 5 |
| 10 | 43.3 | 6.78 | air |  |
| 11 | -83.29 | 1.8 | 1.6968 / 55.5 | element 6 |
| 12 | 45.57 | 7.62 | 1.80518 / 25.4 | element 7 |
| 13 | -238.573 | 2.06 | air |  |
| 14 | -73.562 | 1.8 | 1.8061 / 40.9 | element 8 |
| 15 | infinity | 33.1 | air |  |
| 16 | 1500 | 4.58 | 1.6968 / 55.5 | element 9 |
| 17 | -79.199 | 0.1 | air |  |
| 18 | 74.215 | 7.85 | 1.48749 / 70.2 | element 10 |
| 19 | -74.215 | 2 | 1.76182 / 26.5 | element 11 |
| 20 | -512 | 8.84 | air |  |
| 21 | 45.47 | 5.1 | 1.497 / 81.6 | element 12 |
| 22 | 156 | 0.1 | air |  |
| 23 | 34.619 | 5.65 | 1.48749 / 70.2 | element 13 |
| 24 | 70 | 3 | 1.6425 / 58.4 | element 14 |
| 25 | 44.7 | 11.38 | air |  |
| 26 | 53.554 | 2 | 1.83481 / 42.7 | element 15 |
| 27 | 23.86 | 28.9 | air |  |
| 28 | 48 | 5.4 | 1.48749 / 70.2 | element 16 |
| 29 | 737.998 | 48.6139 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.62 | mm | 0.326 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005572276_Example05P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
