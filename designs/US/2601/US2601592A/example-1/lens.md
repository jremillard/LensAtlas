# Camera lens, 6 elements, 1 mm, f/4

- lens: US2601592A/example-1
- source: US2601592A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Corrected optical objective comprising six simple components axially
aligned and air spaced apart". It has 6 elements with spherical surfaces only. The focal length is 1
mm at f/4, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.033 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2421 | 0.06 | 1.657 / 50.8 | element 1 |
| 2 | 0.5507 | 0.035 | air |  |
| 3 | 0.5 | 0.03 | 1.6258 / 35.7 | element 2 |
| 4 | 0.1702 | 0.024 | air |  |
| 5 | 0.2967 | 0.03 | 1.6134 / 59.3 | element 3 |
| 6 | 0.5025 | 0.073 | air |  |
| 7 | -0.9009 | 0.023 | 1.6098 / 58.3 | element 4 |
| 8 | -0.4 | 0.026 | air |  |
| 9 | -0.197 | 0.03 | 1.6132 / 36.9 | element 5 |
| 10 | -0.8547 | 0.03 | air |  |
| 11 | -0.9091 | 0.05 | 1.657 / 50.8 | element 6 |
| 12 | -0.242 | 0.7779 | air | to the image |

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
  `US02601592-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
