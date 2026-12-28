# Camera lens, 8 elements, 1 mm, f/3.5

- lens: US2676517A/example-1
- source: US2676517A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objectives comprising six air spaced components enclosing a
diaphragm". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with
a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.028 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.242 | 0.065 | 1.6134 / 59.3 | element 1 |
| 2 | 0.5714 | 0.031 | air |  |
| 3 | 0.5405 | 0.031 | 1.6048 / 43.8 | element 2 |
| 4 | 0.1739 | 0.02 | air |  |
| 5 | 0.2985 | 0.04 | 1.6134 / 59.3 | element 3 |
| 6 | -0.8 | 0.02 | 1.5304 / 52 | element 4 |
| 7 | 0.4039 | 0.048 | air |  |
| 8 | -0.5794 | 0.02 | 1.5304 / 52 | element 5 |
| 9 | 0.5 | 0.036 | 1.6134 / 56.8 | element 6 |
| 10 | -0.3846 | 0.02 | air |  |
| 11 | -0.2 | 0.031 | 1.6048 / 43.8 | element 7 |
| 12 | -0.8333 | 0.026 | air |  |
| 13 | -1.0526 | 0.055 | 1.6134 / 59.3 | element 8 |
| 14 | -0.2447 | 0.7747 | air | to the image |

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
  `US02676517-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.6134 here, 1.64 there.
