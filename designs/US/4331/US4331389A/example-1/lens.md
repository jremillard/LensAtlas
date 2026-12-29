# Zoom lens, 12 elements, 77.064 to 144.997 mm, f/4.1

- lens: US4331389A/example-1
- source: US4331389A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 77.064 to 144.997
- f_number: 4.1
- half_field_deg: 16 to 8.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system". It
has 12 elements with spherical surfaces only. The focal length is 77.064 to 144.997 mm at f/4.1,
with a half field of 16 to 8.25 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 13, at the distance s13 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | s13 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 77.064 | 4.1 | 16 | 8.109 | 22.851 | 3.585 | 1.585 | 56.1529 |
| 2 | 144.997 | 4.1 | 8.25 | 27.579 | 1.401 | 5.564 | 3.564 | 56.1239 |

The spaces d change between the positions. Their numbers are those of the surface before them. s13 is
the part of d13 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.431 | 3 | 1.52542 / 64.5 | element 1 |
| 2 | 180.812 | 0.2 | air |  |
| 3 | 51.821 | 1.37 | 1.80518 / 25.4 | element 2 |
| 4 | 37.63 | 7.15 | 1.48749 / 70.1 | element 3 |
| 5 | -750.15 | d5 | air |  |
| 6 | -640 | 2 | 1.618 / 63.4 | element 4 |
| 7 | 34.04 | 4.26 | air |  |
| 8 | -40.35 | 1.5 | 1.618 / 63.4 | element 5 |
| 9 | 51.2 | 2.75 | 1.80518 / 25.4 | element 6 |
| 10 | -2335.559 | d10 | air |  |
| 11 | 107.65 | 4.5 | 1.6425 / 58.4 | element 7 |
| 12 | -33.299 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -63.102 | d13 | air |  |
| 14 | 44.962 | 2.79 | 1.50048 / 65.9 | element 9 |
| 15 | -1774.426 | 2.54 | air |  |
| 16 | 23 | 2.65 | 1.48749 / 70.1 | element 10 |
| 17 | 37.63 | 9.7 | air |  |
| 18 | 180 | 2.31 | 1.8061 / 40.9 | element 11 |
| 19 | 21.73 | 12.55 | air |  |
| 20 | 52 | 3.5 | 1.6485 / 53 | element 12 |
| 21 | -299.94 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.064 | mm | 0.308 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 144.997 | mm | 0.58 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004331389_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
