# Telephoto lens, 4 elements, 100 mm, f/2.8

- lens: US4303314A/embodiment-3
- source: US4303314A
- example: Embodiment 3 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Compact telephoto lens". It has 4 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 9.05
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 11.85 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.593 | 5 | 1.62041 / 58.6 | element 1 |
| 2 | 374.909 | 0.963 | air |  |
| 3 | 30 | 9.778 | 1.62041 / 58.6 | element 2 |
| 4 | 72.507 | 1.778 | air |  |
| 5 | 149.507 | 5.556 | 1.71736 / 29.5 | element 3 |
| 6 | 19.644 | 31.111 | air |  |
| 7 | 70.963 | 1.926 | 1.7847 / 26.1 | element 4 |
| 8 | 187.227 | 36.3781 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004303314_Example03_Tale76.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 1.35 times as large as the lens in the patent.
