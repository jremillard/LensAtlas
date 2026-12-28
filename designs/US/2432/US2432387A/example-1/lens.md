# Camera lens, 4 elements, 100 mm, f/1.9

- lens: US2432387A/example-1
- source: US2432387A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lenses for cinematography". It has 4 elements with spherical surfaces
only. The focal length is 100 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 9.2 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.8 | 12.3 | 1.611 / 58.8 | element 1 |
| 2 | 655.5 | 0.7 | air |  |
| 3 | 46.7 | 10.6 | 1.611 / 58.8 | element 2 |
| 4 | 61.8 | 12.9 | air |  |
| 5 | -201 | 3.7 | 1.72 / 29.3 | element 3 |
| 6 | 35.4 | 13.2 | air |  |
| 7 | 83.3 | 23.2 | 1.734 / 51.1 | element 4 |
| 8 | -63.9 | 63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 63 | mm | 0.252 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02432387-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.611 here, 1.61272 there; index of
  surface 3: 1.611 here, 1.61272 there.
