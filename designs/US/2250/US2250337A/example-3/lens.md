# Camera lens, 6 elements, 1 mm, f/1.4

- lens: US2250337A/example-3
- source: US2250337A
- example: Example 3, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective". It has 6 elements with spherical surfaces only.
The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1124 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8369 | 0.0862 | 1.613 / 59.4 | element 1 |
| 2 | 7.008 | 0.0021 | air |  |
| 3 | 0.4204 | 0.1524 | 1.613 / 59.4 | element 2 |
| 4 | 1.752 | 0.0368 | 1.621 / 36.1 | element 3 |
| 5 | 0.292 | 0.2102 | air |  |
| 6 | -0.3581 | 0.0368 | 1.6457 / 33.9 | element 4 |
| 7 | 0.7508 | 0.1682 | 1.644 / 48.3 | element 5 |
| 8 | -0.5053 | 0.0021 | air |  |
| 9 | 3.003 | 0.1209 | 1.85 / 42 | element 6 |
| 10 | -1.067 | 0.6501 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02250337-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 5: 0.2102 here, 0.215 there; index of
  surface 6: 1.6457 here, 1.64831 there; index of surface 9: 1.85 here, 1.8475 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
