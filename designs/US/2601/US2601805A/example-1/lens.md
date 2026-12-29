# Camera lens, 6 elements, 100 mm, f/1.4

- lens: US2601805A/example-1
- source: US2601805A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Highly corrected four component photographic objective". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half field of
14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.5 | 11.6 | 1.7456 / 44.6 | element 1 |
| 2 | 408.3 | 1.5 | air |  |
| 3 | 40.35 | 17 | 1.62 / 60 | element 2 |
| 4 | 156.05 | 3.5 | 1.621 / 36.2 | element 3 |
| 5 | 25.05 | 22 | air |  |
| 6 | -36.8 | 3.5 | 1.689 / 30.9 | element 4 |
| 7 | 55 | 23 | 1.7456 / 44.6 | element 5 |
| 8 | -51.5 | 1 | air |  |
| 9 | 123.5 | 17 | 1.7456 / 44.6 | element 6 |
| 10 | -204.95 | 54.71 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 54.71 | mm | 0.219 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02601805-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 7: 1.7456 here, 1.744 there; index of
  surface 9: 1.7456 here, 1.67003 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
