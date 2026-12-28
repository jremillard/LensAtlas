# Camera lens, 8 elements, 100 mm, f/1.9

- lens: US2548569A/example-1
- source: US2548569A
- example: Example 1, page 6 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Reversed telephoto objective having a high-index positive front lens
element". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/1.9, with
a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 148.9 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.1 | 37.6 | 1.755 / 47.2 | element 1 |
| 2 | -496 | 13.7 | 1.501 / 56.5 | element 2 |
| 3 | 76.2 | 6.1 | air |  |
| 4 | 93.95 | 14.4 | 1.617 / 38.5 | element 3 |
| 5 | 57.38 | 170.9 | air |  |
| 6 | 410.2 | 20.5 | 1.734 / 51.1 | element 4 |
| 7 | -243.4 | 6.8 | air |  |
| 8 | 2139 | 27.3 | 1.517 / 64.5 | element 5 |
| 9 | -82.91 | 9.6 | 1.689 / 30.9 | element 6 |
| 10 | -128.1 | 15.6 | air |  |
| 11 | 128.1 | 29.3 | 1.501 / 56.5 | element 7 |
| 12 | -81.25 | 9.8 | 1.649 / 33.8 | element 8 |
| 13 | 282.5 | 109 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 109 | mm | 0.436 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 6 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02548569-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.617 here, 1.62045 there.
