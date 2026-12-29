# Camera lens, 6 elements, 100 mm

- lens: US4045128A/table-1
- source: US4045128A
- example: Table 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto objective". It has 6 elements
with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 18.11 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.8306 | 3.625 | 1.48749 / 70.1 | element 1 |
| 2 | -32.7526 | 2.234 | air |  |
| 3 | -28.0632 | 1.25 | 1.8061 / 40.9 | element 2 |
| 4 | -258.3399 | 0.125 | air |  |
| 5 | 40.9645 | 3.25 | 1.48749 / 70.1 | element 3 |
| 6 | -55.6211 | 25.005 | air |  |
| 7 | 8.5369 | 1.25 | 1.58913 / 61.1 | element 4 |
| 8 | 7.6866 | 2.25 | air |  |
| 9 | 36.3034 | 0.75 | 1.7552 / 27.5 | element 5 |
| 10 | 108.9485 | 0.625 | 1.713 / 53.9 | element 6 |
| 11 | 19.0641 | 39.6446 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004045128_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 4 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to an image height of 21.6, half the diagonal of 35
  mm film, but the table is scaled to a focal length of 100 and the patent does not print the real
  one.
- Aperture: the plots of the patent are labelled with this F-number.
