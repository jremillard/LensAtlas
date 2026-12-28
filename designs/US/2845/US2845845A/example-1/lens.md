# Camera lens, 8 elements, 100 mm, f/5.55

- lens: US2845845A/example-1
- source: US2845845A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Orthoscopic wide angle objective". It has 8 elements with spherical
surfaces only. The focal length is 100 mm at f/5.55.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 1 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.22 | 4.04 | 1.657 / 57 | element 1 |
| 2 | 27.44 | 37.02 | air |  |
| 3 | 58.11 | 2.69 | 1.717 / 48 | element 2 |
| 4 | 18.03 | 12.91 | 1.691 / 54 | element 3 |
| 5 | -26.37 | 3.23 | 1.62427 / 46.8 | element 4 |
| 6 | 145.29 | 1.9 | air |  |
| 7 | -140.37 | 3.12 | 1.62411 / 57 | element 5 |
| 8 | 25.47 | 12.48 | 1.691 / 54 | element 6 |
| 9 | -17.42 | 2.6 | 1.717 / 48 | element 7 |
| 10 | -56.15 | 35.77 | air |  |
| 11 | -26.51 | 4.42 | 1.6531 / 33.5 | element 8 |
| 12 | -39.82 | 58.76 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 58.76 | mm | 0.235 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02845845-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text of the patent puts the diaphragm 0.94 in front of surface 7, that is 0.96 behind surface
  6. Use that place.
