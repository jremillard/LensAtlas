# Projection lens, 16 elements, 1 mm, f/2.5

- lens: US8390935B2/example-1
- source: US8390935B2
- example: Example 1 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection
display device". It has 16 elements with spherical surfaces only. The focal length is 1 mm at f/2.5,
with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1065 behind surface 22, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.5381 | 0.3213 | 1.7725 / 49.6 | element 1 |
| 2 | 59.5567 | 0.049 | air |  |
| 3 | 6.2339 | 0.1836 | 1.497 / 81.5 | element 2 |
| 4 | 2.0225 | 0.7804 | air |  |
| 5 | infinity | 0.1714 | 1.497 / 81.5 | element 3 |
| 6 | 2.608 | 0.7031 | air |  |
| 7 | -6.7557 | 0.1469 | 1.618 / 63.3 | element 4 |
| 8 | 5.3815 | 0.8486 | air |  |
| 9 | -6.9325 | 0.3401 | 1.64769 / 33.8 | element 5 |
| 10 | -3.046 | 0.0163 | air |  |
| 11 | 2.4849 | 0.5016 | 1.48749 / 70.2 | element 6 |
| 12 | 10.3946 | 0.8978 | air |  |
| 13 | 10.5436 | 0.1347 | 1.80518 / 25.4 | element 7 |
| 14 | 3.0723 | 2.6445 | air |  |
| 15 | 5.7739 | 0.1428 | 1.6968 / 55.5 | element 8 |
| 16 | 2.3754 | 0.1224 | air |  |
| 17 | 2.6514 | 0.4681 | 1.64769 / 33.8 | element 9 |
| 18 | -5.2899 | 0.8825 | air |  |
| 19 | -4.9453 | 0.1428 | 1.80518 / 25.4 | element 10 |
| 20 | -78.9388 | 1.508 | air |  |
| 21 | 7.4913 | 0.2804 | 1.497 / 81.5 | element 11 |
| 22 | -5.6196 | 1.053 | air |  |
| 23 | 2.2846 | 0.0816 | 1.48749 / 70.2 | element 12 |
| 24 | 1.7596 | 0.5367 | air |  |
| 25 | -1.6999 | 0.0837 | 1.83481 / 42.7 | element 13 |
| 26 | 8.6887 | 0.0408 | air |  |
| 27 | infinity | 0.3478 | 1.497 / 81.5 | element 14 |
| 28 | -1.8639 | 0.0163 | air |  |
| 29 | 5.8284 | 0.4967 | 1.497 / 81.5 | element 15 |
| 30 | -2.1502 | 0.0163 | air |  |
| 31 | 3.4428 | 0.3284 | 1.497 / 81.5 | element 16 |
| 32 | -18.4259 | 1.0722 | air |  |
| 33 | infinity | 3.3 | 1.51633 / 64.1 |  |
| 34 | infinity | 0.0002 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US08390935-1.zmx` from the page
  [projectors](https://www.lens-designs.com/projectors) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
