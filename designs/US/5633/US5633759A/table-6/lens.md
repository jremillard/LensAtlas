# Camera lens, 13 elements, 76.9 mm, f/4.6

- lens: US5633759A/table-6
- source: US5633759A
- example: Table 6 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 76.9
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 76.9 mm at f/4.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 30.25 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.631 | 5.7 | 1.48749 / 70.44 | element 1 |
| 2 | 720.269 | 0.1 | air |  |
| 3 | 77.246 | 2.5 | 1.72342 / 37.99 | element 2 |
| 4 | 39.588 | 8.68 | 1.48749 / 70.44 | element 3 |
| 5 | 359.905 | 2.31 | air |  |
| 6 | -134.793 | 1.4 | 1.7725 / 49.62 | element 4 |
| 7 | 32.71 | 6 | air |  |
| 8 | 44.493 | 2.55 | 1.75 / 25.14 | element 5 |
| 9 | 248.917 | 32.751 | air |  |
| 10 | -38.615 | 1.4 | 1.6968 / 55.46 | element 6 |
| 11 | 48.306 | 2.9 | 1.59551 / 39.22 | element 7 |
| 12 | -96.873 | 6.6 | air |  |
| 13 | -206.323 | 2.7 | 1.51823 / 58.96 | element 8 |
| 14 | -42.442 | 0.2 | air |  |
| 15 | infinity | 1.4 | 1.75 / 25.14 | element 9 |
| 16 | 35.9 | 4.7 | 1.51823 / 58.96 | element 10 |
| 17 | -61.261 | 0.2 | air |  |
| 18 | 45.763 | 3.91 | 1.51823 / 58.96 | element 11 |
| 19 | -75.456 | 33.954 | air |  |
| 20 | 3594.536 | 2.7 | 1.75 / 25.14 | element 12 |
| 21 | -54.749 | 1.37 | air |  |
| 22 | -51.853 | 1.4 | 1.7725 / 49.62 | element 13 |
| 23 | 42.152 | 39.032 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 76.9 | mm | 0.308 | printed | the lens table of Table 6 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005633759_Example06P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
