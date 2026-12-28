# Camera lens, 10 elements, 100 mm, f/2

- lens: US3830559A/example-1
- source: US3830559A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Company Limited from the patent "SUPER-WIDE-ANGLE LENS SYSTEMS FOR
PHOTOGRAPHIC CAMERAS". It has 10 elements with spherical surfaces only. The focal length is 100 mm
at f/2, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 3.75 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.815 | 20.41 | 1.757 / 47.9 | element 1 |
| 2 | 529.953 | 0.82 | air |  |
| 3 | 206.162 | 7.35 | 1.62 / 60.3 | element 2 |
| 4 | 73.791 | 8.16 | air |  |
| 5 | 119.366 | 6.12 | 1.62 / 60.3 | element 3 |
| 6 | 54.314 | 11.84 | air |  |
| 7 | 91.723 | 6.12 | 1.67 / 57.3 | element 4 |
| 8 | 60.836 | 14.29 | air |  |
| 9 | 96.534 | 6.12 | 1.773 / 49.6 | element 5 |
| 10 | 56.518 | 46.94 | 1.596 / 39.2 | element 6 |
| 11 | -237.28 | 9.8 | air |  |
| 12 | -442.731 | 42.86 | 1.773 / 49.6 | element 7 |
| 13 | -51.983 | 6.53 | 1.689 / 31.1 | element 8 |
| 14 | 229.59 | 9.18 | air |  |
| 15 | -283.402 | 11.22 | 1.697 / 55.6 | element 9 |
| 16 | -88.571 | 0.82 | air |  |
| 17 | 374.903 | 15.51 | 1.697 / 55.6 | element 10 |
| 18 | -229.223 | 156.2642 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003830559_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 1: 20.41 here, 20.4165 there;
  thickness of surface 2: 0.82 here, 0.833325 there; thickness of surface 3: 7.35 here, 7.33326
  there; thickness of surface 4: 8.16 here, 8.16659 there; thickness of surface 6: 11.84 here,
  11.8332 there; thickness of surface 10: 46.94 here, 46.9579 there; thickness of surface 12: 42.86
  here, 42.8746 there; thickness of surface 13: 6.53 here, 6.5416 there; thickness of surface 14:
  9.18 here, 9.16658 there; thickness of surface 15: 11.22 here, 11.2082 there; thickness of surface
  16: 0.82 here, 0.833325 there; thickness of surface 17: 15.51 here, 15.4998 there.
- The Zemax file is 0.24 times as large as the lens in the patent.
