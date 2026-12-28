# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US2721501A/example-1
- source: US2721501A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three-component objective". It has 4 elements with spherical surfaces
only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 16.71 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.43 | 4.6 | 1.66994 / 47.2 | element 1 |
| 2 | 181.91 | 0.46 | air |  |
| 3 | 26.44 | 13.45 | 1.56536 / 55.8 | element 2 |
| 4 | -218.39 | 3.1 | 1.68981 / 31.2 | element 3 |
| 5 | 19.52 | 24.71 | air |  |
| 6 | 69.31 | 2.53 | 1.72747 / 28.4 | element 4 |
| 7 | 224.83 | 47.6993 | air | to the image |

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
  `US02721501-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.56536 here, 1.56883 there.
- The text prints the radius of surface 2 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
