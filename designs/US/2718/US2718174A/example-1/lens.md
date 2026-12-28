# Camera lens, 8 elements, 0.95 mm, f/1.3

- lens: US2718174A/example-1
- source: US2718174A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 1.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High aperture photographic objective". It has 8 elements with
spherical surfaces only. The focal length is 0.95 mm at f/1.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.123 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8201 | 0.12 | 1.6713 / 47 | element 1 |
| 2 | 60.83 | 0.004 | air |  |
| 3 | 0.4244 | 0.122 | 1.6713 / 47 | element 2 |
| 4 | 1.3983 | 0.083 | 1.5414 / 47.1 | element 3 |
| 5 | -2.1219 | 0.026 | 1.7572 / 27.5 | element 4 |
| 6 | 0.2829 | 0.18 | air |  |
| 7 | -0.6576 | 0.018 | 1.5414 / 47.1 | element 5 |
| 8 | 0.5712 | 0.1931 | 1.6738 / 47 | element 6 |
| 9 | -0.2386 | 0.0181 | 1.648 / 47.8 | element 7 |
| 10 | -0.77 | 0.004 | air |  |
| 11 | 1.241 | 0.07 | 1.6216 / 60.2 | element 8 |
| 12 | -2.096 | 0.4402 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02718174-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 5: 1.7572 here, 1.7552 there; index of
  surface 8: 1.6738 here, 1.67003 or 1.67003 there; index of surface 9: 1.648 here, 1.64328 there.
