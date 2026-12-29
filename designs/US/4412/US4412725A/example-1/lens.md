# Zoom lens, 8 elements, 20.6 to 38.6 mm, f/2.8

- lens: US4412725A/example-1
- source: US4412725A
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 38.6
- f_number: 2.8
- half_field_deg: 28.8 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear stop diaphragm zoom lens".
It has 8 elements with spherical surfaces only. The focal length is 20.6 to 38.6 mm at f/2.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 20.6 | 2.8 | 28.8 | 31.27 | 23.2228 |
| 2 | 28 | 2.8 | 21.3 | 14.16 | 27.3675 |
| 3 | 38.6 | 2.8 | 15.5 | 1.08 | 33.3053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.7 | 1.53 | 1.8061 / 40.9 | element 1 |
| 2 | 23.37 | 9.1 | air |  |
| 3 | -54.49 | 1.36 | 1.618 / 63.4 | element 2 |
| 4 | 425 | 0.1 | air |  |
| 5 | 60.078 | 2.43 | 1.80518 / 25.4 | element 3 |
| 6 | 126.23 | d6 | air |  |
| 7 | 75.21 | 2.98 | 1.7725 / 49.6 | element 4 |
| 8 | -122 | 0.1 | air |  |
| 9 | 19.175 | 4.26 | 1.72916 / 54.7 | element 5 |
| 10 | 50.501 | 0.1 | air |  |
| 11 | 22.534 | 2.53 | 1.618 / 63.4 | element 6 |
| 12 | 37.05 | 2.53 | air |  |
| 13 | -100.246 | 2.56 | 1.80518 / 25.4 | element 7 |
| 14 | 15.6 | 4.19 | air |  |
| 15 | 68 | 2.54 | 1.8061 / 40.9 | element 8 |
| 16 | -29.3 | d16 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 38.6 | mm | 0.154 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004412725_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
