# Camera lens, 7 elements, 1 mm, f/2.8

- lens: US4046459A/table-3
- source: US4046459A
- example: Table 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus wide angle objective lens
system". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 0.0745 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3064 | 0.0632 | 1.61117 / 55.9 | element 1 |
| 2 | 0.6109 | 0.3152 | air |  |
| 3 | 3.7622 | 0.0526 | 1.60729 / 49.3 | element 2 |
| 4 | 0.7757 | 0.21 | air |  |
| 5 | 1.7619 | 0.1053 | 1.72342 / 38 | element 3 |
| 6 | -9.1853 | 0.15 | air |  |
| 7 | 1.084 | 0.3627 | 1.60311 / 60.7 | element 4 |
| 8 | -1.3336 | 0.291 | air |  |
| 9 | -0.6365 | 0.0351 | 1.74077 / 27.8 | element 5 |
| 10 | 1.8877 | 0.0491 | air |  |
| 11 | -2.563 | 0.0947 | 1.6935 / 53.3 | element 6 |
| 12 | -0.6112 | 0.007 | air |  |
| 13 | -26.827 | 0.0912 | 1.6935 / 53.3 | element 7 |
| 14 | -1.1736 | 1.2807 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table 3 |
| bf | paraxial focus from the last surface of the table |  | 1.2807 | mm | 0.006 | printed | the lens table of Table 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004046459_Example02P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file is 28 times as large as the lens in the patent.
