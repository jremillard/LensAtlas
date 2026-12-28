# Telephoto lens, 6 elements, 100 mm, f/1.5

- lens: US2029806A/example-1
- source: US2029806A
- example: Example 1, page 2 of the PDF
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.5
- half_field_deg: 7
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens from the patent "Objective". It has 6 elements with spherical surfaces only. The
focal length is 100 mm at f/1.5, with a half field of 7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 11.3 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.64 | 11.7 | 1.6202 / 60.2 | element 1 |
| 2 | 493.61 | 1.1 | air |  |
| 3 | 54.11 | 13.8 | 1.6702 / 47.3 | element 2 |
| 4 | 127.66 | 11.7 | 1.5028 / 60.6 | element 3 |
| 5 | -176.6 | 4.2 | 1.72 / 29.5 | element 4 |
| 6 | 35.74 | 22.7 | air |  |
| 7 | 84.19 | 9.4 | 1.6396 / 48.3 | element 5 |
| 8 | -46.15 | 31.9 | 1.54 / 59.6 | element 6 |
| 9 | -108.81 | 36.6701 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02029806-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 5: 1.72 here, 1.71736 there; index of
  surface 7: 1.6396 here, 1.64328 there.
