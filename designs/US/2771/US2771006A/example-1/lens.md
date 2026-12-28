# Camera lens, 6 elements, 100 mm, f/1.3

- lens: US2771006A/example-1
- source: US2771006A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Highly corrected photographic objectives comprising four axially air
spaced components". It has 6 elements with spherical surfaces only. The focal length is 100 mm at
f/1.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 14 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.32 | 11.32 | 1.7169 / 47.8 | element 1 |
| 2 | 358.32 | 0.4 | air |  |
| 3 | 46.32 | 20 | 1.6444 / 47.9 | element 2 |
| 4 | infinity | 2 | 1.5892 / 41 | element 3 |
| 5 | 28.68 | 24 | air |  |
| 6 | -41.32 | 6 | 1.7618 / 26.5 | element 4 |
| 7 | 60.8 | 22 | 1.7449 / 44.7 | element 5 |
| 8 | -55 | 13 | air |  |
| 9 | 90.2 | 16 | 1.7169 / 47.8 | element 6 |
| 10 | -212.6 | 56.1185 | air | to the image |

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
  `US02771006-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
