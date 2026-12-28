# Camera lens, 8 elements, 49.97 mm, f/2.8

- lens: US4923292A/example-2
- source: US4923292A
- example: Example 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.97
- f_number: 2.8
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 49.97 mm at f/2.8, with a half field of
23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 7 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.748 | 1.5 | 1.62012 / 49.6 | element 1 |
| 2 | 28.608 | 14.34 | air |  |
| 3 | 26.525 | 4.94 | 1.6968 / 55.5 | element 2 |
| 4 | 197.685 | 7.57 | air |  |
| 5 | 18.425 | 3.79 | 1.5927 / 35.3 | element 3 |
| 6 | 13.55 | 12.06 | air |  |
| 7 | -12.947 | 1.3 | 1.69895 / 30.1 | element 4 |
| 8 | 129.576 | 5.05 | 1.6968 / 55.5 | element 5 |
| 9 | -17.827 | 0.05 | air |  |
| 10 | 67.312 | 3.68 | 1.79952 / 42.2 | element 6 |
| 11 | -59.77 | 0.65 | air |  |
| 12 | 125.474 | 1.3 | 1.6935 / 53.2 | element 7 |
| 13 | 34.56 | 3.72 | air |  |
| 14 | 171.423 | 3 | 1.60323 / 42.3 | element 8 |
| 15 | -90 | 38.0237 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.97 | mm | 0.2 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004923292_Example02P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
