# Camera lens, 6 elements, 68.1 mm, f/4

- lens: US5930056A/embodiment-1
- source: US5930056A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68.1
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd from the patent "Gauss lens". It has 6 elements with spherical
surfaces only. The focal length is 68.1 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.023 | 5.19 | 1.72 / 50.25 | element 1 |
| 2 | 73.912 | 0.86 | air |  |
| 3 | 21.956 | 5.06 | 1.51633 / 64.15 | element 2 |
| 4 | 107.876 | 2 | 1.62004 / 36.26 | element 3 |
| 5 | 14.866 | 6.99 | air |  |
| 6 | infinity | 11.05 | air | stop |
| 7 | -13.637 | 2 | 1.69895 / 30.12 | element 4 |
| 8 | -26.019 | 3.96 | 1.713 / 53.84 | element 5 |
| 9 | -19.389 | 0.2 | air |  |
| 10 | -137.969 | 5.14 | 1.713 / 53.84 | element 6 |
| 11 | -30.883 | 52 | air |  |
| 12 | infinity | 1 | 1.713 / 53.84 |  |
| 13 | infinity | -10.2975 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.1 | mm | 0.272 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05930056-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
