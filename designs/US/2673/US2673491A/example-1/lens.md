# Camera lens, 6 elements, 1 mm, f/2

- lens: US2673491A/example-1
- source: US2673491A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective comprising four lens members separated by air
spaces and enclosing the diaphragm". It has 6 elements with spherical surfaces only. The focal
length is 1 mm at f/2, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.10931 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5895 | 0.07516 | 1.67125 / 47.1 | element 1 |
| 2 | 1.69657 | 0.00236 | air |  |
| 3 | 0.38554 | 0.08053 | 1.67125 / 47.1 | element 2 |
| 4 | 0.81537 | 0.0655 | 1.69842 / 30.1 | element 3 |
| 5 | 0.25502 | 0.20412 | air |  |
| 6 | -0.28992 | 0.02362 | 1.60266 / 38.4 | element 4 |
| 7 | 0.81537 | 0.12134 | 1.65953 / 57 | element 5 |
| 8 | -0.40771 | 0.00376 | air |  |
| 9 | 8.74182 | 0.06443 | 1.7174 / 48.1 | element 6 |
| 10 | -0.79459 | 0.71436 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.71436 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02673491-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 5: 0.20412 here, 0.113999 there;
  index of surface 7: 1.65953 here, 1.65113 there.
