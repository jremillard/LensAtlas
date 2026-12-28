# Camera lens, 9 elements, 1 mm, f/2

- lens: US4708445A/embodiment-6
- source: US4708445A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio photographic lens
system". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a
half field of 22.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 0.1036 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.206 | 0.0278 | 1.60342 / 38.01 | element 1 |
| 2 | 0.5894 | 0.0402 | air |  |
| 3 | 1.8201 | 0.0676 | 1.72916 / 54.68 | element 2 |
| 4 | -1.7383 | 0.0024 | air |  |
| 5 | 0.4099 | 0.1216 | 1.7725 / 49.66 | element 3 |
| 6 | 0.754 | 0.0304 | air |  |
| 7 | 4.9772 | 0.0233 | 1.58144 / 40.75 | element 4 |
| 8 | 0.3856 | 0.2032 | air |  |
| 9 | -0.473 | 0.0216 | 1.6825 / 44.65 | element 5 |
| 10 | 4.6709 | 0.0929 | 1.72 / 46.03 | element 6 |
| 11 | -0.7102 | 0.002 | air |  |
| 12 | -1.6505 | 0.0573 | 1.7725 / 49.66 | element 7 |
| 13 | -0.5942 | 0.002 | air |  |
| 14 | 3.5444 | 0.0845 | 1.7725 / 49.66 | element 8 |
| 15 | -0.6641 | 0.0255 | 1.7552 / 27.51 | element 9 |
| 16 | -4.3126 | 0.7671 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 6 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004708445_Example06P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 50 times as large as the lens in the patent.
