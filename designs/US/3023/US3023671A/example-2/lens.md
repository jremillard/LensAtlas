# Camera lens, 7 elements, 1 mm, f/1.8

- lens: US3023671A/example-2
- source: US3023671A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 7 elements with spherical surfaces
only. The focal length is 1 mm at f/1.8, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.082 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.539 | 0.025 | 1.62 / 36.3 | element 1 |
| 2 | 0.365 | 0.161 | 1.6779 / 55.52 | element 2 |
| 3 | 1.324 | 0.003 | air |  |
| 4 | 0.34 | 0.078 | 1.60323 / 42.5 | element 3 |
| 5 | 0.676 | 0.021 | 1.62004 / 36.3 | element 4 |
| 6 | 0.243 | 0.162 | air |  |
| 7 | -0.321 | 0.022 | 1.6364 / 35.4 | element 5 |
| 8 | 0.77 | 0.125 | 1.6935 / 53.5 | element 6 |
| 9 | -0.468 | 0.003 | air |  |
| 10 | 3.573 | 0.053 | 1.744 / 44.9 | element 7 |
| 11 | -1.054 | 0.6413 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03023671-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 3: 0.003 here, 0.0300002 there;
  thickness of surface 9: 0.003 here, 0.0300002 there.
