# Zoom lens, 13 elements, 76.9 to 292.5 mm, f/4.6 to 5.87

- lens: US5633759A/table-6
- source: US5633759A
- example: Table 6 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.9 to 292.5
- f_number: 4.6 to 5.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 76.9 to 292.5 mm at f/4.6 to 5.87. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | s9 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.9 | 4.6 | not given | 2.31 | 32.751 | 30.251 | 33.954 | 39.032 |
| 2 | 154.4 | 5.87 | not given | 34.36 | 14.826 | 12.326 | 19.829 | 67.2991 |
| 3 | 292.5 | 5.87 | not given | 63.275 | 5.029 | 2.529 | 0.711 | 96.0258 |

The spaces d change between the positions. Their numbers are those of the surface before them. s9 is
the part of d9 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.631 | 5.7 | 1.48749 / 70.44 | element 1 |
| 2 | 720.269 | 0.1 | air |  |
| 3 | 77.246 | 2.5 | 1.72342 / 37.99 | element 2 |
| 4 | 39.588 | 8.68 | 1.48749 / 70.44 | element 3 |
| 5 | 359.905 | d5 | air |  |
| 6 | -134.793 | 1.4 | 1.7725 / 49.62 | element 4 |
| 7 | 32.71 | 6 | air |  |
| 8 | 44.493 | 2.55 | 1.75 / 25.14 | element 5 |
| 9 | 248.917 | d9 | air |  |
| 10 | -38.615 | 1.4 | 1.6968 / 55.46 | element 6 |
| 11 | 48.306 | 2.9 | 1.59551 / 39.22 | element 7 |
| 12 | -96.873 | 6.6 | air |  |
| 13 | -206.323 | 2.7 | 1.51823 / 58.96 | element 8 |
| 14 | -42.442 | 0.2 | air |  |
| 15 | infinity | 1.4 | 1.75 / 25.14 | element 9 |
| 16 | 35.9 | 4.7 | 1.51823 / 58.96 | element 10 |
| 17 | -61.261 | 0.2 | air |  |
| 18 | 45.763 | 3.91 | 1.51823 / 58.96 | element 11 |
| 19 | -75.456 | d19 | air |  |
| 20 | 3594.536 | 2.7 | 1.75 / 25.14 | element 12 |
| 21 | -54.749 | 1.37 | air |  |
| 22 | -51.853 | 1.4 | 1.7725 / 49.62 | element 13 |
| 23 | 42.152 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.9 | mm | 0.308 | printed | the lens table of Table 6 |
| f_2 | focal length | position 2 | 154.4 | mm | 0.618 | printed | the lens table of Table 6 |
| f_3 | focal length | position 3 | 292.5 | mm | 1.17 | printed | the lens table of Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005633759_Example06P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
