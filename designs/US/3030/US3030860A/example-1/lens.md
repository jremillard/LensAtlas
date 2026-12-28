# Camera lens, 6 elements, 10 mm, f/2.5

- lens: US3030860A/example-1
- source: US3030860A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Projection optical system". It has 6 elements with spherical surfaces
only. The focal length is 10 mm at f/2.5, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 10. The lens table prints only the whole space. The Zemax file has the
  stop 1.876 behind surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.205 | 1.517 / 64.5 | element 1 |
| 2 | 20.35 | 14.928 | air |  |
| 3 | 67.25 | 2.756 | 1.617 / 36.6 | element 2 |
| 4 | -67.25 | 7.717 | air |  |
| 5 | 6.39 | 1.157 | 1.517 / 64.5 | element 3 |
| 6 | -38.14 | 0.066 | air |  |
| 7 | 4.18 | 1.025 | 1.541 / 59.9 | element 4 |
| 8 | 5.31 | 0.766 | air |  |
| 9 | -33.52 | 0.259 | 1.649 / 33.8 | element 5 |
| 10 | 3.74 | 3.776 | air |  |
| 11 | 13.59 | 0.937 | 1.517 / 64.5 | element 6 |
| 12 | -7.82 | 8.87 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 8.87 | mm | 0.0355 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03030860-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
