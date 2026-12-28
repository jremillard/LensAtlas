# Camera lens, 7 elements, 1 mm, f/1.4

- lens: US2019985A/example-1
- source: US2019985A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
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

A camera lens from the patent "Lens". It has 7 elements with spherical surfaces only. The focal
length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.105 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9 | 0.15 | 1.6135 / 59.4 | element 1 |
| 2 | 6.1 | 0.005 | air |  |
| 3 | 0.44 | 0.175 | 1.6135 / 59.4 | element 2 |
| 4 | -1.65 | 0.02 | 1.579 / 40.4 | element 3 |
| 5 | 0.307 | 0.195 | air |  |
| 6 | -0.35 | 0.02 | 1.579 / 40.4 | element 4 |
| 7 | 3.8 | 0.21 | 1.6437 / 48.3 | element 5 |
| 8 | -0.523 | 0.005 | air |  |
| 9 | infinity | 0.08 | 1.6135 / 59.4 | element 6 |
| 10 | -1.12 | 0.005 | air |  |
| 11 | 1.74 | 0.06 | 1.6135 / 59.4 | element 7 |
| 12 | infinity | 0.6073 | air | to the image |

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
  `US02019985-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.579 here, 1.58144 there; index of
  surface 6: 1.579 here, 1.58144 there.
