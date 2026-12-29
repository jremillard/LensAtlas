# Camera lens, 10 elements, 132.3 mm, f/2.06

- lens: US8773783B2/example-3
- source: US8773783B2
- example: Example 3 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 132.3
- f_number: 2.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 10 elements with spherical surfaces only. The focal length is 132.3 mm at f/2.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.64.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.099 | 5.26 | 1.8 / 29.8 | element 1 |
| 2 | 272.833 | 3.17 | air |  |
| 3 | 59.399 | 10.8 | 1.59282 / 68.6 | element 2 |
| 4 | 177.117 | 14.29 | air |  |
| 5 | 44.158 | 6.47 | 1.6968 / 55.5 | element 3 |
| 6 | 94.8 | 2.5 | 1.63555 / 22.7 | element 4 |
| 7 | 541.026 | 4 | 1.80518 / 25.4 | element 5 |
| 8 | 32.38 | 9.17 | air |  |
| 9 | infinity | 34.35 | air | stop |
| 10 | -36.014 | 2.5 | 1.69895 / 30.1 | element 6 |
| 11 | -160.612 | 2.52 | air |  |
| 12 | -72.736 | 7.97 | 1.83481 / 42.7 | element 7 |
| 13 | -41.856 | 0.15 | air |  |
| 14 | 105.321 | 6.96 | 1.7725 / 49.6 | element 8 |
| 15 | -194.34 | 1.5 | air |  |
| 16 | -2009.882 | 2.5 | 1.48749 / 70.2 | element 9 |
| 17 | 68.03 | 5.33 | 1.834 / 37.2 | element 10 |
| 18 | 136.664 | 43.23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 132.3 | mm | 0.529 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 43.23 | mm | 0.173 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08773783-3.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the text prints this height.
