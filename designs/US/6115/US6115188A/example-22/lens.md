# Telephoto lens, 15 elements, 585.2 mm, f/4.12

- lens: US6115188A/example-22
- source: US6115188A
- example: Example 22 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 585.2
- f_number: 4.12
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 585.2 mm at
f/4.12, with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.51633 / 64.1 |  |
| 2 | infinity | 1.5 | air |  |
| 3 | 231.902 | 17.1 | 1.496999 / 81.5 | element 1 |
| 4 | -822.901 | 43.59 | air |  |
| 5 | 150.427 | 13.97 | 1.496999 / 81.5 | element 2 |
| 6 | 2167.786 | 2.59 | air |  |
| 7 | -949.347 | 5.9 | 1.834807 / 42.7 | element 3 |
| 8 | 242.065 | 40.72 | air |  |
| 9 | 114.154 | 13.86 | 1.43387 / 95.1 | element 4 |
| 10 | 4153.906 | 0.5 | air |  |
| 11 | 83.069 | 5 | 1.51633 / 64.1 | element 5 |
| 12 | 64.68 | 45.86 | air |  |
| 13 | 543.282 | 4.65 | 1.805181 / 25.4 | element 6 |
| 14 | -253.137 | 3.3 | 1.834807 / 42.7 | element 7 |
| 15 | 130.218 | 98.91 | air |  |
| 16 | infinity | 7.02 | air | stop |
| 17 | 138 | 2 | 1.846658 / 23.9 | element 8 |
| 18 | 65.924 | 4.66 | 1.603112 / 60.6 | element 9 |
| 19 | -335.894 | 12.07 | air |  |
| 20 | 102.528 | 2.75 | 1.846658 / 23.9 | element 10 |
| 21 | -341.854 | 1.65 | 1.603112 / 60.6 | element 11 |
| 22 | 47.129 | 3.77 | air |  |
| 23 | -149.43 | 1.6 | 1.804 / 46.6 | element 12 |
| 24 | 105.15 | 3.52 | air |  |
| 25 | 121.151 | 2.8 | 1.72 / 43.7 | element 13 |
| 26 | -888.536 | 6.96 | air |  |
| 27 | 79.378 | 4.27 | 1.7495 / 35 | element 14 |
| 28 | -194.536 | 1.9 | 1.846658 / 23.9 | element 15 |
| 29 | 218.38 | 12 | air |  |
| 30 | infinity | 2 | 1.51633 / 64.4 |  |
| 31 | infinity | 103.78 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 585.2 | mm | 2.34 | printed | the lens table of Example 22 |
| bf | paraxial focus from the last surface of the table |  | 103.78 | mm | 0.415 | printed | the lens table of Example 22 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006115188_Example22P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 103.287). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The site has the same lens a second time: `US06115188-22.ZMX`.
