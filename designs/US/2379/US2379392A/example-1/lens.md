# Camera lens, 7 elements, 1 mm, f/1.5

- lens: US2379392A/example-1
- source: US2379392A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective". It has 7 elements with spherical surfaces only.
The focal length is 1 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.112 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8081 | 0.1086 | 1.6135 / 53.5 | element 1 |
| 2 | 6.163 | 0.002 | air |  |
| 3 | 0.397 | 0.1692 | 1.6431 / 48.3 | element 2 |
| 4 | 7.998 | 0.0313 | 1.67605 / 32.3 | element 3 |
| 5 | 0.2737 | 0.2005 | air |  |
| 6 | -0.3642 | 0.0414 | 1.608 / 38.2 | element 4 |
| 7 | 1.2627 | 0.1505 | 1.7385 / 53.5 | element 5 |
| 8 | -0.5439 | 0.002 | air |  |
| 9 | 5.063 | 0.0576 | 1.7385 / 53.5 | element 6 |
| 10 | -2.226 | 0.002 | air |  |
| 11 | 3.367 | 0.0495 | 1.6135 / 59.3 | element 7 |
| 12 | -2.548 | 0.5714 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.5714 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02379392-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.6135 here, 1.6172 there; index of
  surface 4: 1.67605 here, 1.6727 there; thickness of surface 5: 0.2005 here, 0.204 there; index of
  surface 6: 1.608 here, 1.60565 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
