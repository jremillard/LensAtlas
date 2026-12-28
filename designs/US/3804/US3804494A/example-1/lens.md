# Telephoto lens, 6 elements, 100 mm, f/5

- lens: US3804494A/example-1
- source: US3804494A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 6.08
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Company Limited from the patent "TELEPHOTO LENS SYSTEMS HAVING
SMALL TELEPHOTO RATIO". It has 6 elements with spherical surfaces only. The focal length is 100 mm
at f/5, with a half field of 6.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 9.315 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.0833 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.37 | 3 | 1.4875 / 70.2 | element 1 |
| 2 | 87.09 | 1.5 | air |  |
| 3 | 24.47 | 1.5 | 1.7283 / 28.5 | element 2 |
| 4 | 15.93 | 3 | 1.5014 / 56.4 | element 3 |
| 5 | 76.67 | 10 | air |  |
| 6 | infinity | 1.5 | 1.744 / 44.8 | element 4 |
| 7 | 59.87 | 25 | air |  |
| 8 | -12.05 | 1 | 1.713 / 54 | element 5 |
| 9 | -83.24 | 0.5 | air |  |
| 10 | 355.59 | 2.5 | 1.5927 / 35.5 | element 6 |
| 11 | -18.27 | 25.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 25.5 | mm | 0.102 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003804494_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 2 times as large as the lens in the patent.
