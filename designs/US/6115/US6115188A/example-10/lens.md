# Telephoto lens, 14 elements, 490.93 mm, f/4.1

- lens: US6115188A/example-10
- source: US6115188A
- example: Example 10 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 490.93
- f_number: 4.1
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 14 elements with spherical surfaces only. The focal length is 490.93 mm at
f/4.1, with a half field of 2.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.495 | 19 | 1.496999 / 81.6 | element 1 |
| 2 | -351.283 | 0.15 | air |  |
| 3 | 159.444 | 15 | 1.43387 / 95.1 | element 2 |
| 4 | 31432.35 | 3.17 | air |  |
| 5 | -516.52 | 6 | 1.834807 / 42.7 | element 3 |
| 6 | 301.745 | 30.45 | air |  |
| 7 | 132.657 | 14 | 1.496999 / 81.6 | element 4 |
| 8 | 8379.413 | 22.08 | air |  |
| 9 | 75.972 | 8 | 1.48749 / 70.2 | element 5 |
| 10 | 59.171 | 22.8 | air |  |
| 11 | 13718.51 | 5 | 1.846659 / 23.8 | element 6 |
| 12 | -203.722 | 3.5 | 1.772499 / 49.6 | element 7 |
| 13 | 130.311 | 78.5 | air |  |
| 14 | infinity | 5 | air | stop |
| 15 | 137.869 | 2 | 1.805177 / 25.4 | element 8 |
| 16 | 42.021 | 7.5 | 1.712995 / 53.8 | element 9 |
| 17 | -389.647 | 1.5 | air |  |
| 18 | 94.344 | 4.5 | 1.846659 / 23.8 | element 10 |
| 19 | -358.808 | 2 | 1.58913 / 61.2 | element 11 |
| 20 | 40.774 | 6 | air |  |
| 21 | -119.482 | 2 | 1.882997 / 40.8 | element 12 |
| 22 | 122.392 | 7.46 | air |  |
| 23 | 112.383 | 5 | 1.48749 / 70.2 | element 13 |
| 24 | -244.999 | 5 | air |  |
| 25 | 84.638 | 5 | 1.581439 / 40.8 | element 14 |
| 26 | 826.832 | 10 | air |  |
| 27 | infinity | 30 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.2 |  |
| 29 | infinity | 86.5706 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490.93 | mm | 1.96 | printed | the lens table of Example 10 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06115188-10.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
