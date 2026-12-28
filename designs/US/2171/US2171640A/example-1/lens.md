# Camera lens, 6 elements, 1 mm

- lens: US2171640A/example-1
- source: US2171640A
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
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.132 behind surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1 | 0.165 | 1.5647 / 55.8 | element 1 |
| 2 | -0.5807 | 0.035 | 1.6727 / 32.2 | element 2 |
| 3 | -2.3148 | 0.002 | air |  |
| 4 | 0.3306 | 0.172 | 1.6259 / 35.6 | element 3 |
| 5 | 0.2245 | 0.262 | air |  |
| 6 | -0.3111 | 0.052 | 1.5955 / 39.2 | element 4 |
| 7 | 1.7212 | 0.124 | 1.6204 / 60.3 | element 5 |
| 8 | -0.3876 | 0.002 | air |  |
| 9 | 2.6247 | 0.083 | 1.6204 / 60.3 | element 6 |
| 10 | -0.8651 | 0.5524 | air | to the image |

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
  `US02171640-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.5647 here, 1.56883 there.
