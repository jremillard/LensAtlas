# Camera lens, 6 elements, 1 mm, f/1.9

- lens: US2687063A/example-2
- source: US2687063A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Projection optical objective of the telecentric type". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of 12
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.1518 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7751 | 0.1192 | 1.623 / 56.2 | element 1 |
| 2 | 2.6375 | 0.002 | air |  |
| 3 | 0.6182 | 0.2735 | 1.653 / 33.5 | element 2 |
| 4 | 0.3048 | 0.3016 | air |  |
| 5 | -0.3227 | 0.0755 | 1.62 / 36.2 | element 3 |
| 6 | 0.3957 | 0.2095 | 1.623 / 60.3 | element 4 |
| 7 | -0.5197 | 0.002 | air |  |
| 8 | infinity | 0.088 | 1.612 / 58.5 | element 5 |
| 9 | -1.102 | 0.002 | air |  |
| 10 | 1.7553 | 0.0764 | 1.612 / 58.5 | element 6 |
| 11 | -1.443 | 0.8136 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 0.8136 | mm | 0.006 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02687063-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 5: 0.0755 here, 0.0774999 there.
