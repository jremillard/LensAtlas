# Camera lens, 7 elements, 100 mm, f/2

- lens: US2622478A/example-1
- source: US2622478A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective lens system". It has 7 elements with spherical
surfaces only. The focal length is 100 mm at f/2, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 9.9 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.15 | 14.5 | 1.69112 / 54.8 | element 1 |
| 2 | -305.2 | 0.4 | air |  |
| 3 | -267.54 | 5.3 | 1.65017 / 33.7 | element 2 |
| 4 | 99.67 | 0.2 | air |  |
| 5 | 37.18 | 6.6 | 1.69112 / 54.8 | element 3 |
| 6 | 68.86 | 4.4 | 1.54814 / 45.9 | element 4 |
| 7 | 24.09 | 18.9 | air |  |
| 8 | -32.36 | 3.6 | 1.58217 / 38 | element 5 |
| 9 | 119.76 | 9.3 | 1.69112 / 54.8 | element 6 |
| 10 | -51.45 | 2 | air |  |
| 11 | 275.26 | 6 | 1.69112 / 54.8 | element 7 |
| 12 | -95.62 | 56.9082 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02622478-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.65017 here, 1.64831 there.
