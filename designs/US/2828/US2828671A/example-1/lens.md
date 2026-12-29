# Camera lens, 9 elements, 100 mm, f/1.1

- lens: US2828671A/example-1
- source: US2828671A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.1
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Wide aperture photographic objectives". It has 9 elements with
spherical surfaces only. The focal length is 100 mm at f/1.1, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 14.46 behind surface 7, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.6 | 8.7 | 1.6073 / 59.5 | element 1 |
| 2 | 428.3 | 0.6 | air |  |
| 3 | 93 | 8.5 | 1.6073 / 59.5 | element 2 |
| 4 | 163.8 | 1.4 | air |  |
| 5 | 53.5 | 19.4 | 1.717 / 47.9 | element 3 |
| 6 | 872.1 | 4.1 | 1.5927 / 35.4 | element 4 |
| 7 | 33.3 | 25.2 | air |  |
| 8 | -42.6 | 5.4 | 1.6483 / 33.8 | element 5 |
| 9 | 135.7 | 20.5 | 1.717 / 47.9 | element 6 |
| 10 | -58.1 | 0.6 | air |  |
| 11 | 116.3 | 11 | 1.717 / 47.9 | element 7 |
| 12 | infinity | 0.6 | air |  |
| 13 | 142.3 | 2.9 | 1.6259 / 35.6 | element 8 |
| 14 | 96.9 | 7.8 | 1.6385 / 55.5 | element 9 |
| 15 | 518 | 46.1076 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02828671-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 7: 25.2 here, 25.8002 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
