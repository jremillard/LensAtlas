# Camera lens, 9 elements, 100 mm, f/2

- lens: US3736049A/example-1
- source: US3736049A
- example: Example 1 (the only one), page 5 of the PDF
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 37.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "WIDE ANGLE PHOTOGRAPHING LENS". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 37.25
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 11. The lens table prints only the whole space. The Zemax file has the
  stop 1.597 behind surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.238 | 11.189 | 1.62299 / 58.1 | element 1 |
| 2 | 76.224 | 22.727 | air |  |
| 3 | 237.762 | 16.434 | 1.744 / 44.9 | element 2 |
| 4 | 5956.748 | 0.35 | air |  |
| 5 | 213.252 | 6.993 | 1.62299 / 58.1 | element 3 |
| 6 | 63.986 | 38.461 | air |  |
| 7 | 117.098 | 23.427 | 1.7725 / 49.5 | element 4 |
| 8 | -134.266 | 15.743 | 1.5168 / 64.2 | element 5 |
| 9 | 321.241 | 5.245 | air |  |
| 10 | 297.203 | 17.483 | 1.5168 / 64.2 | element 6 |
| 11 | -106.388 | 20.28 | air |  |
| 12 | -67.133 | 18.881 | 1.7847 / 26.1 | element 7 |
| 13 | 253.497 | 4.895 | air |  |
| 14 | -244.755 | 11.888 | 1.74443 / 47.9 | element 8 |
| 15 | -76.923 | 0.35 | air |  |
| 16 | 875.524 | 12.238 | 1.713 / 53.9 | element 9 |
| 17 | -127.295 | 136.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 136.1 | mm | 0.544 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003736049_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 99.316. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 99.3159), `bf`
  (calculated 133.432). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
