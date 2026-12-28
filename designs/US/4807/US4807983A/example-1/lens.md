# Camera lens, 8 elements, 51 mm, f/2.55

- lens: US4807983A/example-1
- source: US4807983A
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51
- f_number: 2.55
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of extended focusing
range with improved stability of picture quality". It has 8 elements with spherical surfaces only.
The focal length is 51 mm at f/2.55, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 246.54 | 2.2 | 1.72 / 50.2 | element 1 |
| 2 | -81.01 | 0.15 | air |  |
| 3 | 22.17 | 2.85 | 1.7859 / 44.2 | element 2 |
| 4 | 58.52 | 0.99 | air |  |
| 5 | -602.47 | 1.46 | 1.60342 / 38 | element 3 |
| 6 | 18.25 | 6.05 | air |  |
| 7 | infinity | 3 | air | stop |
| 8 | -15.31 | 2.52 | 1.68893 / 31.1 | element 4 |
| 9 | -139.71 | 3.5 | 1.713 / 53.8 | element 5 |
| 10 | -19.65 | 0.15 | air |  |
| 11 | 330.52 | 2.98 | 1.7725 / 49.6 | element 6 |
| 12 | -39.86 | 0.88 | air |  |
| 13 | 47.67 | 1.6 | 1.51633 / 64.1 | element 7 |
| 14 | 32.3 | 4.15 | air |  |
| 15 | 325.73 | 1.8 | 1.48749 / 70.2 | element 8 |
| 16 | -768.13 | 38.4629 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51 | mm | 0.204 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04807983-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 6.05, 8.36; d12 = 0.88, 23.97; d14 = 4.15, 27.25.
