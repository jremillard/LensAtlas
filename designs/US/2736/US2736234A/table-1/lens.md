# Camera lens, 3 elements, 100 mm, f/2.8

- lens: US2736234A/table-1
- source: US2736234A
- example: Table 1, page 2 of the PDF
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "OCR SCANNED DOCUMENT". It has 3 elements with spherical surfaces
only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 2. The lens table prints only the whole space. The Zemax file has the
  stop 6.11 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.37 | 6.42 | 1.607 / 59.5 | element 1 |
| 2 | infinity | 13.11 | air |  |
| 3 | -75.08 | 19.11 | 1.648 / 33.8 | element 2 |
| 4 | 36.18 | 5.19 | air |  |
| 5 | 54.61 | 5.46 | 1.615 / 55.5 | element 3 |
| 6 | -60.24 | 70.09 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 70.09 | mm | 0.28 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02736234-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
