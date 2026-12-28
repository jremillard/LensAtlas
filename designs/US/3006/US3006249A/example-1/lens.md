# Camera lens, 8 elements, 100 mm, f/2

- lens: US3006249A/example-1
- source: US3006249A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 8 elements with spherical surfaces
only. The focal length is 100 mm at f/2, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 7 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87 | 6.9 | 1.744 / 44.9 | element 1 |
| 2 | 121.4 | 0.6 | air |  |
| 3 | 33.1 | 10.4 | 1.744 / 44.9 | element 2 |
| 4 | 147.9 | 3 | 1.6668 / 33.09 | element 3 |
| 5 | 24.2 | 5.4 | air |  |
| 6 | 49.4 | 4.4 | 1.72 / 50.31 | element 4 |
| 7 | 60.7 | 10 | air |  |
| 8 | -117.9 | 4.4 | 1.72 / 50.31 | element 5 |
| 9 | -52.2 | 3.9 | air |  |
| 10 | -26.2 | 3 | 1.6989 / 30.05 | element 6 |
| 11 | -182.1 | 10.4 | 1.744 / 44.9 | element 7 |
| 12 | -34.4 | 6 | air |  |
| 13 | -84.3 | 8.9 | 1.744 / 44.9 | element 8 |
| 14 | -61.9 | 64.0575 | air | to the image |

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
  `US03006249-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 101.43. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 4: 1.6668 here, 1.6727 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 101.433). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
