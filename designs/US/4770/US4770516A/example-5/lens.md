# Camera lens, 9 elements, 100.46 mm, f/2.8

- lens: US4770516A/example-5
- source: US4770516A
- example: Example 5 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.46
- f_number: 2.8
- half_field_deg: 12.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system capable
of closeup shooting". It has 9 elements with spherical surfaces only. The focal length is 100.46 mm
at f/2.8, with a half field of 12.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 5.415 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64 | 4.45 | 1.7859 / 44.2 | element 1 |
| 2 | 727.416 | 3.29 | air |  |
| 3 | 31.747 | 5.11 | 1.8061 / 40.9 | element 2 |
| 4 | 66.762 | 2 | air |  |
| 5 | 130.32 | 1.5 | 1.80518 / 25.4 | element 3 |
| 6 | 26.047 | 10.83 | air |  |
| 7 | -24.94 | 1.8 | 1.68893 / 31.1 | element 4 |
| 8 | -403.219 | 5.26 | 1.744 / 44.7 | element 5 |
| 9 | -34.018 | 0.15 | air |  |
| 10 | 244.668 | 4.15 | 1.72 / 42 | element 6 |
| 11 | -57 | 2.5 | air |  |
| 12 | -1351.297 | 3.31 | 1.80518 / 25.4 | element 7 |
| 13 | -68.597 | 4.65 | air |  |
| 14 | -55.555 | 1.5 | 1.8061 / 40.9 | element 8 |
| 15 | 46.035 | 11.41 | air |  |
| 16 | 51.387 | 5.52 | 1.51633 / 64.1 | element 9 |
| 17 | -370 | 47.1644 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.46 | mm | 0.402 | printed | the lens table of Example 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004770516_Example05P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
