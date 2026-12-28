# Telephoto lens, 15 elements, 392.63 mm, f/2.9

- lens: US6115188A/example-7
- source: US6115188A
- example: Example 7 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.63
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 392.63 mm at
f/2.9, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 230.594 | 19.5 | 1.496999 / 81.6 | element 1 |
| 2 | -485.236 | 25 | air |  |
| 3 | 116.456 | 18.5 | 1.496999 / 81.6 | element 2 |
| 4 | 16559.44 | 3.16 | air |  |
| 5 | -598.951 | 5 | 1.834807 / 42.7 | element 3 |
| 6 | 180.809 | 5 | air |  |
| 7 | 101.603 | 18 | 1.43387 / 95.1 | element 4 |
| 8 | -1247.77 | 0.3 | air |  |
| 9 | 61.716 | 8 | 1.51633 / 64.2 | element 5 |
| 10 | 49.261 | 32.01 | air |  |
| 11 | 554.747 | 5.5 | 1.805181 / 25.4 | element 6 |
| 12 | -143.642 | 3.2 | 1.882997 / 40.8 | element 7 |
| 13 | 113.429 | 80.43 | air |  |
| 14 | infinity | 3 | air | stop |
| 15 | 147.302 | 2 | 1.846658 / 23.9 | element 8 |
| 16 | 48.444 | 7.5 | 1.772499 / 49.6 | element 9 |
| 17 | -261.799 | 2.5 | air |  |
| 18 | 94.352 | 4.8 | 1.846659 / 23.8 | element 10 |
| 19 | -180.338 | 2 | 1.696797 / 55.5 | element 11 |
| 20 | 37.593 | 7 | air |  |
| 21 | -125.641 | 2 | 1.772499 / 49.6 | element 12 |
| 22 | 90.522 | 3 | air |  |
| 23 | 71.238 | 7 | 1.48749 / 70.2 | element 13 |
| 24 | -100 | 0.3 | air |  |
| 25 | 56.853 | 5.5 | 1.804 / 46.6 | element 14 |
| 26 | 2177.114 | 0.98 | air |  |
| 27 | -288.865 | 2.5 | 1.882997 / 40.8 | element 15 |
| 28 | 127.69 | 10 | air |  |
| 29 | infinity | 10 | air |  |
| 30 | infinity | 2 | 1.51633 / 64.2 |  |
| 31 | infinity | 52.9099 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.63 | mm | 1.57 | printed | the lens table of Example 7 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06115188-7.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
