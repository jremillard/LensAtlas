# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US3451745A/example-1
- source: US3451745A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "LARGE APERTURE SEVEN-LENS OBJECTIVE LENS SYSTEM". It has 7 elements
with spherical surfaces only. The focal length is 100 mm at f/1.2, with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 16 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110 | 10 | 1.80416 / 46.6 | element 1 |
| 2 | 588.748 | 0.2 | air |  |
| 3 | 51.6 | 14.5 | 1.79446 / 45.4 | element 2 |
| 4 | 100.426 | 3.5 | air |  |
| 5 | 119 | 3 | 1.71736 / 29.5 | element 3 |
| 6 | 32.792 | 32.5 | air |  |
| 7 | -36.5 | 2 | 1.68893 / 31.1 | element 4 |
| 8 | 131.5 | 20 | 1.77252 / 49.6 | element 5 |
| 9 | -56.806 | 0.2 | air |  |
| 10 | -160 | 8.5 | 1.77252 / 49.6 | element 6 |
| 11 | -74.352 | 0.2 | air |  |
| 12 | 122 | 9.5 | 1.77252 / 49.6 | element 7 |
| 13 | 2092.573 | 63.4373 | air | to the image |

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
  `US03451745-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
