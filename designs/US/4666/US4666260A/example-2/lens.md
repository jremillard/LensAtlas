# Telephoto lens, 10 elements, 200 mm, f/1

- lens: US4666260A/example-2
- source: US4666260A
- example: Example 2 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 1
- half_field_deg: 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto macro lens
system". It has 10 elements with spherical surfaces only. The focal length is 200 mm at f/1, with a
half field of 3.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.377 | 5 | 1.48749 / 70.1 | element 1 |
| 2 | 336.126 | 0.5 | air |  |
| 3 | 54.902 | 9.41 | 1.497 / 81.6 | element 2 |
| 4 | 1688.359 | 0.5 | air |  |
| 5 | 42.87 | 6.82 | 1.497 / 81.6 | element 3 |
| 6 | 88.834 | 2.87 | air |  |
| 7 | 151.135 | 2.8 | 1.58921 / 41.1 | element 4 |
| 8 | 30.207 | 10.12 | air |  |
| 9 | -67.785 | 2.5 | 1.63636 / 35.4 | element 5, stop |
| 10 | -507.714 | 3.44 | 1.7725 / 49.7 | element 6 |
| 11 | -106.866 | 0.2 | air |  |
| 12 | 126.104 | 3.67 | 1.7725 / 49.7 | element 7 |
| 13 | -1147.187 | 7.38 | air |  |
| 14 | -225.398 | 2.83 | 1.80518 / 25.4 | element 8 |
| 15 | -69.096 | 0.1 | air |  |
| 16 | -81.029 | 5.5 | 1.7725 / 49.7 | element 9 |
| 17 | 51.45 | 40.65 | air |  |
| 18 | 86.766 | 5 | 1.51633 / 64.1 | element 10 |
| 19 | -378.356 | 75.9061 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04666260-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
