# Camera lens, 8 elements, 100 mm, f/1

- lens: US2701982A/example-1
- source: US2701982A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "OCR SCANNED DOCUMENT". It has 8 elements with spherical surfaces
only. The focal length is 100 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 15.68 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.13 | 10.99 | 1.6751 / 32.3 | element 1 |
| 2 | 559.2 | 0.23 | air |  |
| 3 | 100.12 | 11.45 | 1.6689 / 46.7 | element 2 |
| 4 | 213.54 | 0.23 | air |  |
| 5 | 58.04 | 22.95 | 1.6913 / 53.8 | element 3 |
| 6 | 2551.1 | 2.58 | 1.6751 / 32.3 | element 4 |
| 7 | 32.39 | 30.66 | air |  |
| 8 | -40.42 | 2.74 | 1.6992 / 30.2 | element 5 |
| 9 | 192.98 | 27.92 | 1.6204 / 60.2 | element 6 |
| 10 | -55.53 | 0.23 | air |  |
| 11 | 192.98 | 7.98 | 1.6913 / 53.8 | element 7 |
| 12 | -225.3 | 0.23 | air |  |
| 13 | 175.09 | 8.48 | 1.6913 / 53.8 | element 8 |
| 14 | -203.55 | 56 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 56 | mm | 0.224 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02701982-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.6751 here, 1.6727 there; index of
  surface 6: 1.6751 here, 1.6727 there.
