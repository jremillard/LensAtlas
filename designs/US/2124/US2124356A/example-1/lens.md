# Camera lens, 7 elements, 100 mm, f/1.5

- lens: US2124356A/example-1
- source: US2124356A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.5
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 7 elements with spherical surfaces
only. The focal length is 100 mm at f/1.5, with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 12.32 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.2 | 10.8 | 1.6369 / 56 | element 1 |
| 2 | 309.2 | 0.52 | air |  |
| 3 | 38.36 | 12.1 | 1.6707 / 47.4 | element 2 |
| 4 | 107.22 | 7.8 | 1.4644 / 66 | element 3 |
| 5 | -269.2 | 2 | 1.689 / 30.9 | element 4 |
| 6 | 23.68 | 16.4 | air |  |
| 7 | 207 | 22.7 | 1.6574 / 50.8 | element 5 |
| 8 | -23.4 | 3.6 | 1.54832 / 53.3 | element 6 |
| 9 | 57 | 8 | 1.6574 / 50.8 | element 7 |
| 10 | -224.2 | 41.193 | air | to the image |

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
  `US02124356-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent prints the radii without signs. The signs are those of the Zemax file; the printed
  focal length follows with them.
- The Zemax file differs from the patent: index of surface 1: 1.6369 here, 1.63854 there.
