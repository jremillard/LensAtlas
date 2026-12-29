# Fisheye lens, 4 elements, 100 mm, f/8

- lens: US2126126A/table-1
- source: US2126126A
- example: Table 1, page 3 of the PDF
- type: fisheye lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens from the patent "Photographic objective". It has 4 elements with spherical surfaces
only. The focal length is 100 mm at f/8, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 110.28 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6.55 | 1.62313 / 57 | element 1 |
| 2 | 215.58 | 112.64 | air |  |
| 3 | -42.7 | 6.81 | 1.51746 / 58.9 | element 2 |
| 4 | -21.2 | 1.31 | air |  |
| 5 | -16.15 | 2.99 | 1.55088 / 49.6 | element 3 |
| 6 | 100.88 | 6.42 | 1.60284 / 60.6 | element 4 |
| 7 | -23.08 | 157.8809 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02126126-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 2: 112.64 here, 65.9662 there; index
  of surface 6: 1.60284 here, 1.62041 there.
