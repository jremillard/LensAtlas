# Camera lens, 6 elements, 1 mm, f/4

- lens: US2601594A/example-1
- source: US2601594A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Corrected optical objective comprising six simple components axially
aligned and air spaced apart". It has 6 elements with spherical surfaces only. The focal length is 1
mm at f/4, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.03 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2421 | 0.06 | 1.657 / 50.8 | element 1 |
| 2 | 0.5507 | 0.035 | air |  |
| 3 | 0.5 | 0.03 | 1.6258 / 35.7 | element 2 |
| 4 | 0.1692 | 0.029 | air |  |
| 5 | 0.2857 | 0.03 | 1.691 / 54.8 | element 3 |
| 6 | 0.4425 | 0.06 | air |  |
| 7 | -0.7143 | 0.03 | 1.691 / 54.8 | element 4 |
| 8 | -0.3788 | 0.032 | air |  |
| 9 | -0.1953 | 0.03 | 1.6205 / 36.2 | element 5 |
| 10 | -0.8368 | 0.03 | air |  |
| 11 | -0.9091 | 0.05 | 1.657 / 50.8 | element 6 |
| 12 | -0.2421 | 0.7815 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02601594-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
