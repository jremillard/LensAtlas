# Camera lens, 7 elements, 100 mm, f/1.4

- lens: US3005379A/table-a
- source: US3005379A
- example: Table A, page 2 of the PDF
- type: camera lens
- elements: 7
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

A camera lens from the patent "High-speed gaussian dual objective". It has 7 elements with spherical
surfaces only. The focal length is 100 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 11.21 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.99 | 18.24 | 1.6779 / 55.5 | element 1 |
| 2 | -456.9 | 3.01 | 1.6889 / 31.2 | element 2 |
| 3 | 296.75 | 0.32 | air |  |
| 4 | 38.38 | 10.94 | 1.67 / 47.2 | element 3 |
| 5 | 60.52 | 4.49 | 1.6166 / 36.6 | element 4 |
| 6 | 25.33 | 23.21 | air |  |
| 7 | -34.69 | 3.61 | 1.6727 / 32.2 | element 5 |
| 8 | 126.21 | 15.43 | 1.6583 / 57.3 | element 6 |
| 9 | -49.54 | 0.32 | air |  |
| 10 | 214.42 | 9.5 | 1.744 / 44.9 | element 7 |
| 11 | -85.21 | 57.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table A |
| bf | paraxial focus from the last surface of the table |  | 57.99 | mm | 0.232 | printed | the lens table of Table A |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03005379-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
