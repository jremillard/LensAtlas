# Camera lens, 10 elements, 72 mm, f/4.1

- lens: US5061053A/example-1
- source: US5061053A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72
- f_number: 4.1
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo K.K. from the patent "Telephoto zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 72 mm at f/4.1, with a half field of 17.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 22.78 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.821 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 39.226 | 2.04 | air |  |
| 3 | 40.89 | 9.35 | 1.51633 / 64.1 | element 2 |
| 4 | -194.297 | 9.25 | air |  |
| 5 | -73.745 | 1.5 | 1.6968 / 55.5 | element 3 |
| 6 | 54.282 | 2.3 | air |  |
| 7 | -60.886 | 1.6 | 1.6968 / 55.5 | element 4 |
| 8 | 30.057 | 3.9 | 1.80518 / 25.4 | element 5 |
| 9 | 409.381 | 23.68 | air |  |
| 10 | 65.971 | 4.46 | 1.51633 / 64.1 | element 6 |
| 11 | -65.971 | 0.1 | air |  |
| 12 | 43.333 | 5.51 | 1.51633 / 64.1 | element 7 |
| 13 | -43.333 | 1.7 | 1.80518 / 25.4 | element 8 |
| 14 | -439.612 | 33.71 | air |  |
| 15 | 80.409 | 4.54 | 1.58267 / 46.4 | element 9 |
| 16 | -195.051 | 11.78 | air |  |
| 17 | -26.679 | 1.7 | 1.58913 / 61.2 | element 10 |
| 18 | -80.821 | 39.8434 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72 | mm | 0.288 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005061053_Example01P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
