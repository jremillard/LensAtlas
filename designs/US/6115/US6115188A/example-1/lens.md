# Telephoto lens, 15 elements, 293.58 mm, f/2.9

- lens: US6115188A/example-1
- source: US6115188A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.58
- f_number: 2.9
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 293.58 mm at
f/2.9, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.154 | 16.56 | 1.496999 / 81.5 | element 1 |
| 2 | -352.589 | 14.11 | air |  |
| 3 | 96.004 | 11.02 | 1.496999 / 81.5 | element 2 |
| 4 | 793.095 | 4.07 | air |  |
| 5 | -311.697 | 4 | 1.785896 / 44.2 | element 3 |
| 6 | 127.604 | 0.15 | air |  |
| 7 | 79.467 | 13.88 | 1.43387 / 95.1 | element 4 |
| 8 | -483.755 | 0.17 | air |  |
| 9 | 51.083 | 5.9 | 1.48749 / 70.2 | element 5 |
| 10 | 40.134 | 26.71 | air |  |
| 11 | 1686.885 | 4.61 | 1.805181 / 25.4 | element 6 |
| 12 | -107.66 | 2.2 | 1.834807 / 42.7 | element 7 |
| 13 | 94.265 | 40.4 | air |  |
| 14 | infinity | 8.51 | air | stop |
| 15 | 79.49 | 1.8 | 1.846658 / 23.9 | element 8 |
| 16 | 35.239 | 7.2 | 1.719995 / 50.2 | element 9 |
| 17 | -238.114 | 0.95 | air |  |
| 18 | 129.72 | 4.25 | 1.846658 / 23.9 | element 10 |
| 19 | -97.425 | 1.65 | 1.603112 / 60.6 | element 11 |
| 20 | 36.658 | 5.52 | air |  |
| 21 | -76.051 | 1.6 | 1.772499 / 49.6 | element 12 |
| 22 | 66.247 | 2.82 | air |  |
| 23 | 78.646 | 9.3 | 1.719995 / 50.2 | element 13 |
| 24 | -39.586 | 1.8 | 1.834 / 37.2 | element 14 |
| 25 | -155.699 | 4 | air |  |
| 26 | 81.751 | 5.5 | 1.696797 / 55.5 | element 15 |
| 27 | infinity | 8 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.1 |  |
| 29 | infinity | 59.3221 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.58 | mm | 1.17 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06115188-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
