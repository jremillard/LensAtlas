# Camera lens, 6 elements, 1 mm, f/6.3

- lens: US2452909A/example-1
- source: US2452909A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three-component telephoto type optical objective". It has 6 elements
with spherical surfaces only. The focal length is 1 mm at f/6.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.0573 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4184 | 0.0161 | 1.518 / 60.3 | element 1 |
| 2 | -1.477 | 0.01 | 1.699 / 30.5 | element 2 |
| 3 | 2.286 | 0.001 | air |  |
| 4 | 0.1913 | 0.0201 | 1.518 / 60.3 | element 3 |
| 5 | 0.8582 | 0.1205 | air |  |
| 6 | -2.51 | 0.01 | 1.699 / 30.5 | element 4 |
| 7 | 0.1446 | 0.1173 | air |  |
| 8 | 0.3464 | 0.0251 | 1.579 / 40.4 | element 5 |
| 9 | -0.2279 | 0.008 | 1.623 / 60.3 | element 6 |
| 10 | -2.174 | 0.547 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.547 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02452909-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 8: 1.579 here, 1.58144 there.
