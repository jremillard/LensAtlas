# Camera lens, 7 elements, 100 mm, f/4

- lens: US2824495A/example-1
- source: US2824495A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Wide-angle photographic and cinematographic objective". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 37.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 11.97 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.14 | 4.94 | 1.6228 / 56.9 | element 1 |
| 2 | 56.47 | 12.79 | air |  |
| 3 | 146.22 | 4.8 | 1.623 / 58.1 | element 2 |
| 4 | 65.26 | 45.05 | air |  |
| 5 | 110.07 | 16.53 | 1.6261 / 39.1 | element 3 |
| 6 | -188.08 | 0.53 | air |  |
| 7 | 51.35 | 6.8 | 1.4707 / 67.2 | element 4 |
| 8 | 173.06 | 15.97 | air |  |
| 9 | -105.23 | 3.85 | 1.699 / 30.1 | element 5 |
| 10 | 56.09 | 4.48 | air |  |
| 11 | 219.09 | 3.19 | 1.6727 / 32.2 | element 6 |
| 12 | 141.28 | 11.21 | 1.6779 / 55.3 | element 7 |
| 13 | -55.6 | 130.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 130.36 | mm | 0.521 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02824495-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 7: 1.4707 here, 1.47401 there.
