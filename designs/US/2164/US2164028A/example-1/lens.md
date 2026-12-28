# Camera lens, 6 elements, 1 mm

- lens: US2164028A/example-1
- source: US2164028A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 6 elements with spherical surfaces
only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.097 behind surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.506 | 0.133 | 1.603 / 61 | element 1 |
| 2 | 2.51 | 0.003 | air |  |
| 3 | 0.32 | 0.107 | 1.67 / 47 | element 2 |
| 4 | 0.77 | 0.027 | air |  |
| 5 | 1.271 | 0.036 | 1.689 / 31 | element 3 |
| 6 | 0.1986 | 0.187 | air |  |
| 7 | -2.62 | 0.036 | 1.501 / 57 | element 4 |
| 8 | 0.287 | 0.231 | 1.67 / 47 | element 5 |
| 9 | -0.356 | 0.044 | 1.673 / 32 | element 6 |
| 10 | -0.855 | 0.3801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02164028-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 9: 0.044 here, 0.041 there.
