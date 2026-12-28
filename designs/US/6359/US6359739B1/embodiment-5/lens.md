# Telephoto lens, 12 elements, 200 mm, f/4

- lens: US6359739B1/embodiment-5
- source: US6359739B1
- example: Embodiment 5 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has
12 elements with spherical surfaces only. The focal length is 200 mm at f/4, with a half field of
6.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.509 | 2.7 | 1.80518 / 25.4 | element 1 |
| 2 | 79.018 | 3.997 | air |  |
| 3 | 134.784 | 7.988 | 1.497 / 81.6 | element 2 |
| 4 | -170.737 | 0.75 | air |  |
| 5 | 52.21 | 7.976 | 1.497 / 81.6 | element 3 |
| 6 | 233.456 | 0.2 | air |  |
| 7 | 68.399 | 2 | 1.804 / 46.6 | element 4 |
| 8 | 36.527 | 8.132 | 1.48749 / 70.2 | element 5 |
| 9 | 155.309 | 3.418 | air |  |
| 10 | -1529.582 | 1.8 | 1.72916 / 54.7 | element 6 |
| 11 | 27.642 | 7.228 | 1.69895 / 30.1 | element 7 |
| 12 | 78.554 | 5.794 | air |  |
| 13 | 11433.261 | 1.85 | 1.6968 / 55.5 | element 8 |
| 14 | 139.989 | 53.409 | air |  |
| 15 | 145.763 | 9.404 | 1.618 / 63.4 | element 9 |
| 16 | -44.203 | 2 | 1.80518 / 25.4 | element 10 |
| 17 | -69.546 | 1 | air |  |
| 18 | infinity | 38.984 | air | stop |
| 19 | -62.328 | 2 | 1.48749 / 70.2 | element 11 |
| 20 | 48.808 | 11.428 | air |  |
| 21 | 62.621 | 4.661 | 1.7725 / 49.6 | element 12 |
| 22 | 230.4 | 57.2857 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006359739_Example05P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
