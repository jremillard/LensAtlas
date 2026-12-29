# Camera lens, 7 elements, 1 mm, f/2

- lens: US2959102A/example-1
- source: US2959102A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objectives". It has 7 elements with spherical surfaces only.
The focal length is 1 mm at f/2, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: -0.1474 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5842 | 0.0795 | 1.6935 / 53.5 | element 1 |
| 2 | 1.3333 | 0.002 | air |  |
| 3 | 0.4094 | 0.106 | 1.6935 / 53.5 | element 2 |
| 4 | 3.1211 | 0.022 | 1.6083 / 39.58 | element 3 |
| 5 | 0.2587 | 0.2904 | air |  |
| 6 | -0.2351 | 0.022 | 1.7003 / 30.28 | element 4 |
| 7 | -0.7194 | 0.0854 | 1.6935 / 53.5 | element 5 |
| 8 | -0.2901 | 0.002 | air |  |
| 9 | -1.0341 | 0.051 | 1.6935 / 53.5 | element 6 |
| 10 | -0.6757 | 0.002 | air |  |
| 11 | 4.223 | 0.06 | 1.6935 / 53.5 | element 7 |
| 12 | -1.5925 | 0.7017 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.7017 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02959102-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
