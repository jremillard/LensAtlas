# Telephoto lens, 5 elements, 100 mm, f/4

- lens: US2171274A/example-1
- source: US2171274A
- example: Example 1, page 3 of the PDF
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 7.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens from the patent "Telehotographic objective". It has 5 elements with spherical
surfaces only. The focal length is 100 mm at f/4, with a half field of 7.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 2. The lens table prints only the whole space. The Zemax file has the
  stop 8.61 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.057 | 4.55 | 1.55226 / 63.3 | element 1 |
| 2 | infinity | 17.61 | air |  |
| 3 | -25.924 | 1.8 | 1.56735 / 42.8 | element 2 |
| 4 | 9.077 | 7.37 | 1.5891 / 61.3 | element 3 |
| 5 | -24.582 | 5.21 | 1.59667 / 39.1 | element 4 |
| 6 | 18.515 | 7.98 | air |  |
| 7 | 39.119 | 2.46 | 1.67165 / 32.3 | element 5 |
| 8 | -53.602 | 51.1748 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02171274-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
