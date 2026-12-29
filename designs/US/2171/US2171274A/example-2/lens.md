# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US2171274A/example-2
- source: US2171274A
- example: Example 2, page 4 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 15
- wavelength_um: 0.6563
- reading: AI

## Description

A camera lens from the patent "Telehotographic objective". It has 6 elements with spherical surfaces
only. The focal length is 100 mm at f/6.3, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the C line (656.3 nm).

## System

- Object at infinity.
- Stop: 2.32 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.02 | 5.23 | 1.56696 / 63.1 | element 1 |
| 2 | -31.35 | 1.18 | 1.62064 / 35.7 | element 2 |
| 3 | -321.15 | 0 | air |  |
| 4 | 22.85 | 1.31 | 1.61769 / 60.4 | element 3 |
| 5 | 32.88 | 7.83 | air |  |
| 6 | -296.5 | 2.16 | 1.66596 / 41.8 | element 4 |
| 7 | 16.58 | 18.29 | air |  |
| 8 | 40.6 | 3.26 | 1.4649 / 65.2 | element 5 |
| 9 | -32.5 | 0.66 | 1.66798 / 47 | element 6 |
| 10 | -222.7 | 45.1256 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02171274-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.61769 here, 1.62041 there; index of
  surface 6: 1.66596 here, 1.66755 there; index of surface 9: 1.66798 here, 1.67003 or 1.67003
  there.
- The patent prints the indices for the red C line only.
