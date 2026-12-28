# Camera lens, 9 elements, 41.2 mm, f/2.89

- lens: US7656591B2/example-1
- source: US7656591B2
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.2
- f_number: 2.89
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus lens system and image-taking device".
It has 9 elements with spherical surfaces only. The focal length is 41.2 mm at f/2.89, with a half
field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.752 | 3 | 1.83481 / 42.72 | element 1 |
| 2 | 32.115 | 5.7 | air |  |
| 3 | 130 | 4.1 | 1.75692 / 31.59 | element 2 |
| 4 | -492.062 | 1 | air |  |
| 5 | 138.964 | 2.4 | 1.49782 / 82.56 | element 3 |
| 6 | 19.308 | 16 | air |  |
| 7 | 42.141 | 4.6 | 1.788 / 47.38 | element 4 |
| 8 | -310.529 | 2.4 | 1.56732 / 42.72 | element 5 |
| 9 | 73.8 | 6.5 | air |  |
| 10 | 80.318 | 6 | 1.618 / 63.38 | element 6 |
| 11 | -37.349 | 1 | air |  |
| 12 | infinity | 4.5 | air | stop |
| 13 | -28.492 | 9.2 | 1.71736 / 29.52 | element 7 |
| 14 | 70.877 | 1.9 | air |  |
| 15 | -95.52 | 3.2 | 1.48749 / 70.45 | element 8 |
| 16 | -25.721 | 0.1 | air |  |
| 17 | 270.998 | 3.4 | 1.804 / 46.58 | element 9 |
| 18 | -59.752 | 56.4995 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.2 | mm | 0.165 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007656591_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d4 = 1, 5.28; d9 = 6.5, 2.21.
