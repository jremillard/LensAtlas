# Zoom lens, 18 elements, 51.5 mm, f/2.9

- lens: US7289274B1/embodiment-5
- source: US7289274B1
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 2.9
- half_field_deg: 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Telescopic zoom lens system". It has 18 elements
with spherical surfaces only. The focal length is 51.5 mm at f/2.9, with a half field of 16.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 21. The lens table prints only the whole space. The Zemax file has the
  stop 12.18 behind surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.398 | 2.3 | 1.744 / 44.8 | element 1 |
| 2 | 56.082 | 7.84 | 1.48749 / 70.2 | element 2 |
| 3 | 180.272 | 0.1 | air |  |
| 4 | 66.104 | 6.43 | 1.497 / 81.6 | element 3 |
| 5 | 230.241 | 15.23 | air |  |
| 6 | 54.225 | 2 | 1.80518 / 25.4 | element 4 |
| 7 | 42.675 | 1.05 | air |  |
| 8 | 48.313 | 8.82 | 1.48749 / 70.2 | element 5 |
| 9 | -1617.704 | 2.3 | air |  |
| 10 | -181.711 | 1.2 | 1.804 / 46.6 | element 6 |
| 11 | 26.585 | 4.85 | air |  |
| 12 | -50.615 | 1.2 | 1.48749 / 70.2 | element 7 |
| 13 | 30.138 | 3.6 | 1.84666 / 23.8 | element 8 |
| 14 | 311.871 | 1.65 | air |  |
| 15 | -52.317 | 1.1 | 1.72916 / 54.7 | element 9 |
| 16 | -100.273 | 19.04 | air |  |
| 17 | 174.749 | 2.14 | 1.7725 / 49.6 | element 10 |
| 18 | -174.749 | 1.06 | air |  |
| 19 | -4485.526 | 4.73 | 1.497 / 81.6 | element 11 |
| 20 | -29.038 | 1.1 | 1.80518 / 25.4 | element 12 |
| 21 | -49.755 | 13.18 | air |  |
| 22 | 73.832 | 2.65 | 1.7725 / 49.6 | element 13 |
| 23 | 743.114 | 0.5 | air |  |
| 24 | 22.109 | 7.93 | 1.497 / 81.6 | element 14 |
| 25 | -105.602 | 1.58 | 1.65844 / 50.9 | element 15 |
| 26 | 24.579 | 14.57 | air |  |
| 27 | 120.433 | 5.2 | 1.60562 / 43.7 | element 16 |
| 28 | -28.928 | 3 | air |  |
| 29 | -22.288 | 1.24 | 1.801 / 35 | element 17 |
| 30 | -67.039 | 0.65 | air |  |
| 31 | 95.907 | 2.07 | 1.48749 / 70.2 | element 18 |
| 32 | 3646.801 | 39.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | the lens table of Embodiment 5 |
| bf | paraxial focus from the last surface of the table |  | 39.7 | mm | 0.159 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007289274_Example05P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
