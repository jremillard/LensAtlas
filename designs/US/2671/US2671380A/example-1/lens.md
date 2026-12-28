# Camera lens, 8 elements, 1 mm, f/3.5

- lens: US2671380A/example-1
- source: US2671380A
- example: Example 1 (the only one), page 5 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic optical objective lens system". It has 8 elements with
spherical surfaces only. The focal length is 1 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.02317 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5108 | 0.0493 | 1.613 / 57.3 | element 1 |
| 2 | 1.217 | 0.0041 | air |  |
| 3 | 0.2453 | 0.1297 | 1.516 / 64 | element 2 |
| 4 | 0.1672 | 0.0616 | air |  |
| 5 | infinity | 0.0205 | 1.596 / 39.2 | element 3 |
| 6 | 0.1416 | 0.0534 | 1.613 / 58.6 | element 4 |
| 7 | infinity | 0.0534 | air |  |
| 8 | infinity | 0.0493 | 1.613 / 58.6 | element 5 |
| 9 | -0.2415 | 0.0246 | 1.596 / 39.2 | element 6 |
| 10 | infinity | 0.0657 | air |  |
| 11 | -0.1871 | 0.0848 | 1.516 / 64 | element 7 |
| 12 | -0.2253 | 0.0144 | air |  |
| 13 | -3.7296 | 0.0534 | 1.606 / 43.9 | element 8 |
| 14 | -0.5852 | 0.606 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.606 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02671380-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 13: -3.7296 here, -37.3132 there.
