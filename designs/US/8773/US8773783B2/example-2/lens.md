# Camera lens, 10 elements, 83.3 mm, f/1.8

- lens: US8773783B2/example-2
- source: US8773783B2
- example: Example 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83.3
- f_number: 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 10 elements with spherical surfaces only. The focal length is 83.3 mm at f/1.8.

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
| 1 | 102.902 | 2.53 | 1.84666 / 23.8 | element 1 |
| 2 | 163.192 | 0.15 | air |  |
| 3 | 43.649 | 5.86 | 1.5924 / 68.3 | element 2 |
| 4 | 122.954 | 1.73 | air |  |
| 5 | 40.248 | 9.19 | 1.72916 / 54.7 | element 3 |
| 6 | 94.917 | 1.3 | 1.69591 / 17.7 | element 4 |
| 7 | 262.229 | 2.7 | 1.80518 / 25.4 | element 5 |
| 8 | 25.845 | 8.06 | air |  |
| 9 | infinity | 20.75 | air | stop |
| 10 | -28.746 | 2.4 | 1.72825 / 28.5 | element 6 |
| 11 | -137.398 | 1.08 | air |  |
| 12 | -63.671 | 8.56 | 1.883 / 40.8 | element 7 |
| 13 | -36.024 | 0.15 | air |  |
| 14 | 96.577 | 4.6 | 1.7725 / 49.6 | element 8 |
| 15 | -115.161 | 1.5 | air |  |
| 16 | -135.342 | 1.9 | 1.62588 / 35.7 | element 9 |
| 17 | 70.73 | 4.54 | 1.883 / 40.8 | element 10 |
| 18 | -389.95 | 39.11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.3 | mm | 0.333 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 39.11 | mm | 0.156 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08773783-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the text prints this height.
