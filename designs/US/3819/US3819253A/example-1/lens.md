# Camera lens, 6 elements, 300 mm, f/4.5

- lens: US3819253A/example-1
- source: US3819253A
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 4.5
- half_field_deg: 4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "TELEPHOTO LENS SYSTEM". It has 6
elements with spherical surfaces only. The focal length is 300 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 50 behind surface 7, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.944 | 13 | 1.48749 / 70.1 | element 1 |
| 2 | -240.523 | 4 | air |  |
| 3 | -234.162 | 3 | 1.6935 / 53.3 | element 2 |
| 4 | 427.76 | 0.1 | air |  |
| 5 | 95.45 | 11 | 1.618 / 63.4 | element 3 |
| 6 | -613.827 | 3 | 1.7398 / 31.7 | element 4 |
| 7 | 184.817 | 100 | air |  |
| 8 | -41.868 | 2 | 1.713 / 54 | element 5 |
| 9 | 126.591 | 4 | 1.5927 / 35.6 | element 6 |
| 10 | -57.411 | 84.7866 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003819253_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this angle.
