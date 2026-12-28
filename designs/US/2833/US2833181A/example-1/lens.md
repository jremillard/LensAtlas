# Camera lens, 4 elements, 100 mm, f/4

- lens: US2833181A/example-1
- source: US2833181A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Telephoto objective". It has 4 elements with spherical surfaces only.
The focal length is 100 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 3. The lens table prints only the whole space. The Zemax file has the
  stop 20.11 behind surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.8 | 5.79 | 1.52542 / 64.5 | element 1 |
| 2 | -42.63 | 1.89 | 1.66755 / 41.9 | element 2 |
| 3 | 64.55 | 26.11 | air |  |
| 4 | 62.95 | 2.63 | 1.691 / 54.8 | element 3 |
| 5 | -182.82 | 31.89 | air |  |
| 6 | -25.79 | 1.58 | 1.54814 / 45.9 | element 4 |
| 7 | -72.08 | 36.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 36.1 | mm | 0.144 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02833181-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
