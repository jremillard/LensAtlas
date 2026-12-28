# Telephoto lens, 15 elements, 490.56 mm, f/4.1

- lens: US6115188A/example-24
- source: US6115188A
- example: Example 24 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 490.56
- f_number: 4.1
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 490.56 mm at
f/4.1, with a half field of 2.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.51633 / 64.1 |  |
| 2 | infinity | 1.5 | air |  |
| 3 | 239.798 | 14.3 | 1.496999 / 81.5 | element 1 |
| 4 | -585.8 | 48.85 | air |  |
| 5 | 117.916 | 14.4 | 1.496999 / 81.5 | element 2 |
| 6 | -4012.478 | 1.78 | air |  |
| 7 | -597.656 | 5 | 1.834807 / 42.7 | element 3 |
| 8 | 193.601 | 19.16 | air |  |
| 9 | 98.885 | 13.8 | 1.43387 / 95.1 | element 4 |
| 10 | -2042.619 | 1.5 | air |  |
| 11 | 69.144 | 8 | 1.51633 / 64.1 | element 5 |
| 12 | 52.129 | 20.52 | air |  |
| 13 | 734.785 | 4 | 1.805181 / 25.4 | element 6 |
| 14 | -217.95 | 3 | 1.834807 / 42.7 | element 7 |
| 15 | 138.354 | 93.55 | air |  |
| 16 | infinity | 17.65 | air | stop |
| 17 | 164.033 | 1.7 | 1.846658 / 23.9 | element 8 |
| 18 | 44.438 | 5.4 | 1.834807 / 42.7 | element 9 |
| 19 | -496.476 | 1.5 | air |  |
| 20 | 95.332 | 3.3 | 1.846658 / 23.9 | element 10 |
| 21 | -205.46 | 1.6 | 1.6779 / 55.3 | element 11 |
| 22 | 38.854 | 4.45 | air |  |
| 23 | -96.365 | 1.7 | 1.733997 / 51.5 | element 12 |
| 24 | 96.367 | 3.23 | air |  |
| 25 | 143.981 | 4 | 1.696797 / 55.5 | element 13 |
| 26 | -389.655 | 0.3 | air |  |
| 27 | 62.574 | 7.6 | 1.517417 / 52.4 | element 14 |
| 28 | -62.574 | 1.8 | 1.72 / 43.7 | element 15 |
| 29 | -235.693 | 30 | air |  |
| 30 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 31 | infinity | 70.28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490.56 | mm | 1.96 | printed | the lens table of Example 24 |
| bf | paraxial focus from the last surface of the table |  | 70.28 | mm | 0.281 | printed | the lens table of Example 24 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006115188_Example24P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 70.9504). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
