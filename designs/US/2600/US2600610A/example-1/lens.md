# Camera lens, 7 elements, 100 mm, f/1.44

- lens: US2600610A/example-1
- source: US2600610A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.44
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High-aperture and high-transmission three component objective". It
has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.44, with a half field
of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 10.9 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.44 | 9.5 | 1.693 / 43 | element 1 |
| 2 | 443.4 | 0.3 | air |  |
| 3 | 36.99 | 11.9 | 1.6929 / 52.4 | element 2 |
| 4 | 78.85 | 7.75 | 1.4875 / 70 | element 3 |
| 5 | -804.6 | 1.8 | 1.7229 / 28.5 | element 4 |
| 6 | 24.06 | 14.9 | air |  |
| 7 | infinity | 4.8 | 1.5112 / 50.9 | element 5 |
| 8 | 57.47 | 19.5 | 1.6666 / 48.4 | element 6 |
| 9 | -22.41 | 5 | 1.6072 / 56.7 | element 7 |
| 10 | -102.8 | 43.6978 | air | to the image |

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
  `US02600610-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.693 here, 1.68578 there; index of
  surface 3: 1.6929 here, 1.691 there; index of surface 5: 1.7229 here, 1.72828 there.
