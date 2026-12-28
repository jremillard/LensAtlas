# Telephoto lens, 9 elements, 291.95 mm, f/4.66

- lens: US7239455B2/example-1
- source: US7239455B2
- example: Example 1 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291.95
- f_number: 4.66
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fujinon Corporation from the patent "Telephoto lens". It has 9 elements with
spherical surfaces only. The focal length is 291.95 mm at f/4.66, with a half field of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.668 | 8.94 | 1.70154 / 41.1 | element 1 |
| 2 | 154.99 | 13.27 | air |  |
| 3 | 127.54 | 2.9 | 1.8061 / 33.3 | element 2 |
| 4 | 48.901 | 0.48 | air |  |
| 5 | 48.803 | 16.36 | 1.43875 / 95 | element 3 |
| 6 | -1650.8 | 0.25 | air |  |
| 7 | 81.457 | 30 | 1.62041 / 60.4 | element 4 |
| 8 | 227.58 | 5.55 | air |  |
| 9 | 1463.5 | 4.2 | 1.80518 / 25.5 | element 5 |
| 10 | -88.987 | 2.8 | 1.744 / 44.8 | element 6 |
| 11 | 69.551 | 32.87 | air |  |
| 12 | infinity | 37.08 | air | stop |
| 13 | 147.6 | 3 | 1.7432 / 49.3 | element 7 |
| 14 | 59.167 | 16.37 | air |  |
| 15 | 73.26 | 2.1 | 1.80518 / 25.5 | element 8 |
| 16 | 42.11 | 8.54 | 1.8061 / 33.3 | element 9 |
| 17 | 205.07 | 70.1765 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291.95 | mm | 1.17 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07239455-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
