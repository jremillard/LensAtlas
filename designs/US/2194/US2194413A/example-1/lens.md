# Camera lens, 6 elements, 1 mm, f/2

- lens: US2194413A/example-1
- source: US2194413A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Objectives for photographic or like purposes". It has 6 elements with
spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1021 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9013 | 0.0812 | 1.613 / 59.3 | element 1 |
| 2 | 25.04 | 0.0065 | air |  |
| 3 | 0.4064 | 0.1512 | 1.613 / 59.3 | element 2 |
| 4 | 0.696 | 0.0438 | 1.6137 / 37.2 | element 3 |
| 5 | 0.2657 | 0.1921 | air |  |
| 6 | -0.3047 | 0.0438 | 1.6468 / 33.8 | element 4 |
| 7 | 0.45 | 0.1597 | 1.6437 / 48.3 | element 5 |
| 8 | -0.4091 | 0.002 | air |  |
| 9 | 1.746 | 0.1015 | 1.6437 / 48.3 | element 6 |
| 10 | -1.001 | 0.684 | air | to the image |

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
  `US02194413-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.613 here, 1.62299 there; index of
  surface 3: 1.613 here, 1.62299 there; radius of surface 4: 0.696 here, 0.683147 there; index of
  surface 6: 1.6468 here, 1.64831 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
