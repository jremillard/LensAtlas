# Camera lens, 6 elements, 1 mm, f/2

- lens: US2983192A/example-1
- source: US2983192A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 6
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

A camera lens from the patent "Optical objectives". It has 6 elements with spherical surfaces only.
The focal length is 1 mm at f/2, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1354 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.629 | 0.0821 | 1.6935 / 53.5 | element 1 |
| 2 | 1.4124 | 0.002 | air |  |
| 3 | 0.3788 | 0.109 | 1.6935 / 53.5 | element 2 |
| 4 | 2 | 0.0245 | 1.60545 / 38 | element 3 |
| 5 | 0.2481 | 0.2754 | air |  |
| 6 | -0.2528 | 0.0246 | 1.70035 / 30.3 | element 4 |
| 7 | -1.8433 | 0.00143 | air |  |
| 8 | -1.6313 | 0.0918 | 1.717 / 47.9 | element 5 |
| 9 | -0.3143 | 0.003 | air |  |
| 10 | 5.5791 | 0.067 | 1.717 / 47.9 | element 6 |
| 11 | -0.8779 | 0.6932 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.6932 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02983192-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text of the patent puts the stop 0.137 in front of surface 6, that is 0.1384 behind surface 5.
  Use that place.
