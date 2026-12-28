# Camera lens, 7 elements, 100 mm, f/1.5

- lens: US2894431A/example-1
- source: US2894431A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 7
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

A camera lens from the patent "Optical objective". It has 7 elements with spherical surfaces only.
The focal length is 100 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 12.1 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97 | 12.6 | 1.613 / 59.5 | element 1 |
| 2 | 456.3 | 1.3 | air |  |
| 3 | 54.5 | 24 | 1.613 / 59.5 | element 2 |
| 4 | infinity | 4 | 1.5704 / 48.1 | element 3 |
| 5 | 33.3 | 25.1 | air |  |
| 6 | -46.2 | 5.4 | 1.6545 / 33.8 | element 4 |
| 7 | 63.9 | 26.2 | 1.62 / 60 | element 5 |
| 8 | -63.9 | 0.6 | air |  |
| 9 | 97 | 9.1 | 1.62 / 60 | element 6 |
| 10 | infinity | 0.6 | air |  |
| 11 | 136.85 | 26.9 | 1.62 / 60 | element 7 |
| 12 | -276.9 | 45.776 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02894431-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.6545 here, 1.64831 there.
