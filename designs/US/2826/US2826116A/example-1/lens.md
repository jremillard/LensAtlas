# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US2826116A/example-1
- source: US2826116A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective consisting of five lens elements". It has 5
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.101 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.448 | 0.04 | 1.6584 / 50.8 | element 1 |
| 2 | 1.425 | 0.003 | air |  |
| 3 | 0.314 | 0.074 | 1.6676 / 41.9 | element 2 |
| 4 | 0.638 | 0.026 | air |  |
| 5 | 0.849 | 0.027 | 1.74 / 28.2 | element 3 |
| 6 | 0.201 | 0.181 | air |  |
| 7 | -0.239 | 0.019 | 1.6645 / 35.9 | element 4 |
| 8 | -0.368 | 0.003 | air |  |
| 9 | -3.551 | 0.096 | 1.6935 / 53.5 | element 5 |
| 10 | -0.328 | 0.738 | air | to the image |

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
  `US02826116-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
