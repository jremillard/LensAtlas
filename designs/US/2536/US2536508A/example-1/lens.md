# Camera lens, 5 elements, 100 mm, f/1.4

- lens: US2536508A/example-1
- source: US2536508A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 5 elements with spherical surfaces
only. The focal length is 100 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 14.15 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.14 | 21.35 | 1.6073 / 49.2 | element 1 |
| 2 | -300.75 | 10.66 | air |  |
| 3 | -83.76 | 15.01 | 1.7234 / 38 | element 2 |
| 4 | -40.3 | 7.9 | 1.6483 / 33.8 | element 3 |
| 5 | 53.73 | 20.15 | air |  |
| 6 | 167.28 | 11.84 | 1.6204 / 60.3 | element 4 |
| 7 | -167.28 | 0.79 | air |  |
| 8 | 120.11 | 22.13 | 1.6204 / 60.3 | element 5 |
| 9 | -122.48 | 69 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 69 | mm | 0.276 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02536508-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
