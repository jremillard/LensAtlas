# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4289385A/example-1
- source: US4289385A
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographic lens with rear
stop diaphragm". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/2.8, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.735 | 10.853 | 1.60311 / 60.7 | element 1 |
| 2 | 210.9 | 1.29 | air |  |
| 3 | 33.385 | 15.872 | 1.51633 / 64.1 | element 2 |
| 4 | 77.025 | 3.155 | air |  |
| 5 | 3392.655 | 3.591 | 1.80518 / 25.4 | element 3 |
| 6 | 22.917 | 9.9 | air |  |
| 7 | -33.391 | 3.353 | 1.74077 / 27.8 | element 4 |
| 8 | -29.895 | 2.321 | air |  |
| 9 | 43.549 | 3.234 | 1.66446 / 35.8 | element 5 |
| 10 | 238.081 | 51.2792 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004289385_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 1: 10.853 here, 10.8538 there;
  thickness of surface 4: 3.155 here, 3.15593 there; thickness of surface 7: 3.353 here, 3.35393
  there; thickness of surface 8: 2.321 here, 2.32195 there.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d5 = 3.591, 1.80518, 25.4.
- The Zemax file is 0.50001 times as large as the lens in the patent.
- Stop: the drawing shows it behind the last lens, but the patent does not print its distance.
