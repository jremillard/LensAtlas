# Telephoto lens, 13 elements, 135 mm, f/3.9

- lens: US4871241A/example-1
- source: US4871241A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 3.9
- half_field_deg: 8.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system".
It has 13 elements with spherical surfaces only. The focal length is 135 mm at f/3.9, with a half
field of 8.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 17. The lens table prints only the whole space. The Zemax file has the
  stop 2.35 behind surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.08 | 4.59 | 1.48749 / 70.2 | element 1 |
| 2 | 1080.03 | 0.1 | air |  |
| 3 | 85 | 2.2 | 1.80518 / 25.4 | element 2 |
| 4 | 53.5 | 0.15 | air |  |
| 5 | 55.555 | 6.03 | 1.497 / 81.6 | element 3 |
| 6 | -533.185 | 20.86 | air |  |
| 7 | -146.228 | 1.28 | 1.7725 / 49.6 | element 4 |
| 8 | 38.421 | 2.11 | 1.80518 / 25.4 | element 5 |
| 9 | 68.597 | 2.56 | air |  |
| 10 | -50.31 | 1.28 | 1.7432 / 49.3 | element 6 |
| 11 | 32.535 | 3.86 | 1.80518 / 25.4 | element 7 |
| 12 | 267.123 | 8.92 | air |  |
| 13 | 132.321 | 3.6 | 1.7432 / 49.3 | element 8 |
| 14 | -62.8 | 0.1 | air |  |
| 15 | 31.787 | 7.76 | 1.48749 / 70.2 | element 9 |
| 16 | -35.19 | 1.29 | 1.80518 / 25.4 | element 10 |
| 17 | 152.991 | 17.05 | air |  |
| 18 | 128.547 | 3.71 | 1.64769 / 33.8 | element 11 |
| 19 | -47.616 | 17.29 | air |  |
| 20 | -23 | 1.2 | 1.7859 / 44.2 | element 12 |
| 21 | 296.503 | 3 | 1.5927 / 35.3 | element 13 |
| 22 | -60.96 | 51.8754 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004871241_Example01P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
