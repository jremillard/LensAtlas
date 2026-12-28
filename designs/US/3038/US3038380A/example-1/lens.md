# Camera lens, 7 elements, 1 mm, f/4

- lens: US3038380A/example-1
- source: US3038380A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Asymmetrical photographic objective". It has 7 elements with
spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.04494 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.70887 | 0.18589 | 1.62041 / 60.3 | element 1 |
| 2 | -1.83258 | 0.03724 | 1.50137 / 56.5 | element 2 |
| 3 | 0.28631 | 0.11142 | air |  |
| 4 | 0.95897 | 0.23023 | 1.7552 / 27.5 | element 3 |
| 5 | 2.37442 | 0.15065 | air |  |
| 6 | -0.53539 | 0.07447 | 1.6516 / 58.4 | element 4 |
| 7 | -0.21315 | 0.02274 | 1.72339 / 38 | element 5 |
| 8 | 0.95212 | 0.12393 | 1.66672 / 48.4 | element 6 |
| 9 | -0.42835 | 0.00284 | air |  |
| 10 | -3.01095 | 0.06196 | 1.69067 / 54.9 | element 7 |
| 11 | -0.6838 | 1.1613 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.1613 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003038380_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 2: 1.50137 here, 1.51037 there.
