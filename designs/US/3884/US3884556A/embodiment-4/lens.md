# Camera lens, 8 elements, 1 mm, f/2.8

- lens: US3884556A/embodiment-4
- source: US3884556A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus wide-angle lens system". It
has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.02837 behind surface 8, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9929 | 0.2032 | 1.7234 / 38 | element 1 |
| 2 | 2.9465 | 0.0041 | air |  |
| 3 | 1.7084 | 0.061 | 1.6228 / 57.1 | element 2 |
| 4 | 0.4157 | 0.1557 | air |  |
| 5 | 1.3437 | 0.061 | 1.713 / 54 | element 3 |
| 6 | 0.4614 | 0.1642 | air |  |
| 7 | 0.8417 | 0.3711 | 1.6141 / 55 | element 4 |
| 8 | -1.8323 | 0.1028 | air |  |
| 9 | -4.5279 | 0.2536 | 1.7618 / 27.1 | element 5 |
| 10 | -0.4098 | 0.0549 | 1.8052 / 25.4 | element 6 |
| 11 | 2.378 | 0.05 | air |  |
| 12 | -2.3062 | 0.1016 | 1.618 / 63.4 | element 7 |
| 13 | -0.6202 | 0.0061 | air |  |
| 14 | 39.7139 | 0.0976 | 1.618 / 63.4 | element 8 |
| 15 | -1.1628 | 1.5318 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 1.5318 | mm | 0.00613 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003884556_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 24 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to this angle.
