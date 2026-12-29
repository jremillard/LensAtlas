# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US2807983A/example-2
- source: US2807983A
- example: Example 2, page 6 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Five component high speed objective of modified gaussian type". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 13.47 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.606 | 9.087 | 1.717 / 47.9 | element 1 |
| 2 | 161.485 | 0.104 | air |  |
| 3 | 34.105 | 9.021 | 1.691 / 54.8 | element 2 |
| 4 | 102.703 | 3.786 | air |  |
| 5 | 126.178 | 4.297 | 1.7274 / 28.4 | element 3 |
| 6 | 21.393 | 23.475 | air |  |
| 7 | -22.424 | 2.272 | 1.6034 / 38 | element 4 |
| 8 | -28.35 | 0.104 | air |  |
| 9 | -1612.96 | 11.737 | 1.713 / 53.9 | element 5 |
| 10 | -36.188 | 5.339 | air |  |
| 11 | -44.612 | 1.761 | 1.6034 / 42.5 | element 6 |
| 12 | -60.297 | 50.725 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 50.725 | mm | 0.203 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 6 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02807983-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 8: -28.35 here, -30.7 there.
- Field: the text only says that lenses of this kind have a full angle of 42 to 48 degrees.
