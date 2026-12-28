# Camera lens, 8 elements, 1 mm, f/3.5

- lens: US2774280A/example-1
- source: US2774280A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objectives comprising six air spaced components in axial
alignment". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with
a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.027 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6253 | 0.035 | 1.651 / 55.8 | element 1 |
| 2 | -3.2258 | 0.0002 | air |  |
| 3 | 0.5102 | 0.047 | 1.651 / 55.8 | element 2 |
| 4 | -3.3333 | 0.03 | 1.5263 / 51 | element 3 |
| 5 | 0.6452 | 0.024 | air |  |
| 6 | -1.0309 | 0.027 | 1.6727 / 32.2 | element 4 |
| 7 | 0.831 | 0.047 | air |  |
| 8 | -1.0309 | 0.027 | 1.6727 / 32.2 | element 5 |
| 9 | 0.831 | 0.024 | air |  |
| 10 | -0.6452 | 0.03 | 1.5263 / 51 | element 6 |
| 11 | 3.3333 | 0.047 | 1.651 / 55.8 | element 7 |
| 12 | -0.5102 | 0.0002 | air |  |
| 13 | 2.7027 | 0.035 | 1.651 / 55.8 | element 8 |
| 14 | -0.6363 | 0.8015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02774280-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
