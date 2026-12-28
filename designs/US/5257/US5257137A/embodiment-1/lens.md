# Camera lens, 9 elements, 51.6 mm

- lens: US5257137A/embodiment-1
- source: US5257137A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Photo-taking lens for an underwater camera". It
has 9 elements with spherical surfaces only. The focal length is 51.6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 6.14 behind surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.5168 / 64.1 |  |
| 2 | infinity | 43.0605 | air |  |
| 3 | 35.336 | 3.5 | 1.76684 / 46.8 | element 1 |
| 4 | 17.014 | 9 | air |  |
| 5 | 31.805 | 3.5 | 1.80518 / 25.4 | element 2 |
| 6 | 71.705 | 0.1 | air |  |
| 7 | 36.369 | 5 | 1.79668 / 45.4 | element 3 |
| 8 | -72.941 | 2 | 1.71736 / 29.5 | element 4 |
| 9 | 32.415 | 8.84 | air |  |
| 10 | -55.01 | 2.5 | 1.86074 / 23 | element 5 |
| 11 | 71.364 | 0.7 | air |  |
| 12 | 222.194 | 7.3 | 1.79668 / 45.4 | element 6 |
| 13 | -24.641 | 0.1 | air |  |
| 14 | 35.473 | 3.5 | 1.79631 / 40.9 | element 7 |
| 15 | 55.18 | 4.4407 | air |  |
| 16 | 259.906 | 6 | 1.60717 / 40.3 | element 8 |
| 17 | -33.23 | 1.7 | air |  |
| 18 | -31.796 | 2 | 1.79668 / 45.4 | element 9 |
| 19 | 664.6 | 45.047 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 45.047 | mm | 0.18 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005257137_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d2 = 43.0605, 24.2389, 5.4172; d15 = 4.4407, 23.2623, 42.084.
