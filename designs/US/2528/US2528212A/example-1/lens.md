# Camera lens, 7 elements, 1 mm, f/1.86

- lens: US2528212A/example-1
- source: US2528212A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective". It has 7 elements with spherical surfaces only.
The focal length is 1 mm at f/1.86.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.077 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7928 | 0.1038 | 1.6915 / 55 | element 1 |
| 2 | 2.9671 | 0.0021 | air |  |
| 3 | 0.5066 | 0.1405 | 1.6915 / 55 | element 2 |
| 4 | -2.9671 | 0.0519 | 1.6226 / 39.5 | element 3 |
| 5 | 0.7928 | 0.0415 | air |  |
| 6 | -2.9671 | 0.0415 | 1.6535 / 33.5 | element 4 |
| 7 | 0.3313 | 0.107 | air |  |
| 8 | 0.9957 | 0.1558 | 1.6915 / 55 | element 5 |
| 9 | -0.2885 | 0.0415 | 1.5736 / 52 | element 6 |
| 10 | 0.8116 | 0.0104 | air |  |
| 11 | 0.7645 | 0.0935 | 1.7181 / 48.1 | element 7 |
| 12 | -2.0087 | 0.5263 | air | to the image |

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
  `US02528212-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 9: 1.5736 here, 1.57135 there; radius of
  surface 11: 0.7645 here, 0.724618 there.
