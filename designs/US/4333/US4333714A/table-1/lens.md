# Camera lens, 7 elements, 28 mm, f/2.8

- lens: US4333714A/table-1
- source: US4333714A
- example: Table 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 2.8
- half_field_deg: 37.84
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Vivitar Corporation from the patent "Compact wide angle lens". It has 7 elements
with spherical surfaces only. The focal length is 28 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.22 behind surface 8, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.85 | 3.08 | 1.564 / 60.8 | element 1 |
| 2 | 525.96 | 0.2 | air |  |
| 3 | 43.704 | 2 | 1.658 / 57.3 | element 2 |
| 4 | 10.686 | 13.51 | air |  |
| 5 | 27.96 | 5 | 1.723 / 38 | element 3 |
| 6 | -88.64 | 1.38 | air |  |
| 7 | -51.1 | 4 | 1.613 / 58.6 | element 4 |
| 8 | -19.674 | 4.22 | air |  |
| 9 | -15.412 | 1.5 | 1.785 / 26.1 | element 5 |
| 10 | 56.41 | 0.85 | air |  |
| 11 | -71.028 | 2.6 | 1.72 / 50.3 | element 6 |
| 12 | -17.375 | 0.2 | air |  |
| 13 | -239.3 | 2.46 | 1.697 / 55.5 | element 7 |
| 14 | -26.573 | 39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004333714_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 28.039. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- Field: the plots of the patent are labelled up to this angle.
