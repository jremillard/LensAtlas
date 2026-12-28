# Camera lens, 6 elements, 100 mm, f/1.5

- lens: US2541484A/example-1
- source: US2541484A
- example: Example 1, page 5 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Objectives of petzval type with a high index collective lens element
cemented to lower index dispersive element". It has 6 elements with spherical surfaces only. The
focal length is 100 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 53.98 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.91 | 19.36 | 1.517 / 64.5 | element 1 |
| 2 | -76.88 | 6.34 | 1.649 / 33.8 | element 2 |
| 3 | 1608 | 0.97 | air |  |
| 4 | 79.53 | 11.62 | 1.744 / 45.8 | element 3 |
| 5 | 144.64 | 74.35 | air |  |
| 6 | 42.3 | 16.54 | 1.697 / 56.2 | element 4 |
| 7 | -77.49 | 4.13 | 1.673 / 32.2 | element 5 |
| 8 | 121.34 | 18.22 | air |  |
| 9 | -38.45 | 2.07 | 1.617 / 36.6 | element 6 |
| 10 | -966.2 | 10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 10 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02541484-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
