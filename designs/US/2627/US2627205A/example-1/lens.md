# Camera lens, 6 elements, 1 mm, f/2.3

- lens: US2627205A/example-1
- source: US2627205A
- example: Example 1, page 5 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.3
- half_field_deg: 25
- wavelength_um: 0.4861
- reading: AI

## Description

A camera lens from the patent "Corrected four-unit photographic objective comprising two half
systems enclosing thediaphragm". It has 6 elements with spherical surfaces only. The focal length is
1 mm at f/2.3, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the F line (486.1 nm).

## System

- Object at infinity.
- Stop: 0.08867 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.64174 | 0.06108 | 1.62856 / 60.3 | element 1 |
| 2 | 1.78419 | 0.00394 | air |  |
| 3 | 0.44511 | 0.0729 | 1.66758 / 57 | element 2 |
| 4 | 1.08963 | 0.0729 | air |  |
| 5 | 0.97278 | 0.04138 | 1.63245 / 36.2 | element 3 |
| 6 | 0.2754 | 0.18423 | air |  |
| 7 | -0.2754 | 0.03941 | 1.66045 / 33.9 | element 4 |
| 8 | 1.78419 | 0.08079 | 1.66782 / 50.9 | element 5 |
| 9 | -0.40689 | 0.00197 | air |  |
| 10 | 3.63341 | 0.05911 | 1.70254 / 53.5 | element 6 |
| 11 | -0.62343 | 0.698 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.698 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02627205-3.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.66758 here, 1.6583 there; index of
  surface 5: 1.63245 here, 1.62495 or 1.63636 there; index of surface 7: 1.66045 here, 1.64831
  there.
- The patent prints the indices for the blue F line only.
