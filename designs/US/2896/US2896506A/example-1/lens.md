# Camera lens, 7 elements, 1 mm, f/1.8

- lens: US2896506A/example-1
- source: US2896506A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High aperture wide-angle objective lens". It has 7 elements with
spherical surfaces only. The focal length is 1 mm at f/1.8, with a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1155 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6024 | 0.1 | 1.7197 / 50.2 | element 1 |
| 2 | 1.398 | 0.0028 | air |  |
| 3 | 0.3943 | 0.1361 | 1.662 / 57.7 | element 2 |
| 4 | 4.792 | 0.025 | 1.6206 / 38 | element 3 |
| 5 | 0.2439 | 0.2444 | air |  |
| 6 | -0.2562 | 0.0428 | 1.785 / 25.9 | element 4 |
| 7 | -0.3443 | 0.0028 | air |  |
| 8 | -1.516 | 0.1472 | 1.7197 / 50.2 | element 5 |
| 9 | -0.4267 | 0.0028 | air |  |
| 10 | 1.944 | 0.0889 | 1.691 / 54.1 | element 6 |
| 11 | -2.903 | 0.0333 | 1.785 / 25.9 | element 7 |
| 12 | 5.855 | 0.5637 | air | to the image |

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
  `US002896506_Example01_Tale03.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 11: 0.0333 here, 0.051 there.
