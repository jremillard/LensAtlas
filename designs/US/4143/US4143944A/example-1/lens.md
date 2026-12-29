# Camera lens, 10 elements, 100 mm

- lens: US4143944A/example-1
- source: US4143944A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Large aperture wide-angle
photographic lens". It has 10 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 10.07 behind surface 9, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118 | 18 | 1.7432 / 49.4 | element 1 |
| 2 | 357 | 0.86 | air |  |
| 3 | 208.2 | 3.43 | 1.51633 / 64.1 | element 2 |
| 4 | 48.1 | 25.14 | air |  |
| 5 | 257.1 | 7.23 | 1.51633 / 64.1 | element 3 |
| 6 | 71.6 | 11.43 | air |  |
| 7 | 102.5 | 44.05 | 1.8061 / 40.9 | element 4 |
| 8 | -61.9 | 8.66 | 1.62588 / 35.7 | element 5 |
| 9 | -782.2 | 19.71 | air |  |
| 10 | -110.2 | 12.43 | 1.734 / 51.5 | element 6 |
| 11 | -68.2 | 3.43 | 1.80518 / 25.4 | element 7 |
| 12 | 295.4 | 10 | air |  |
| 13 | -334.3 | 12.43 | 1.734 / 51.5 | element 8 |
| 14 | -96 | 0.29 | air |  |
| 15 | -714.7 | 11.43 | 1.713 / 53.9 | element 9 |
| 16 | -120.5 | 2.86 | air |  |
| 17 | 442.1 | 11.09 | 1.757 / 47.9 | element 10 |
| 18 | -359.7 | 107.5685 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US004143944_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
