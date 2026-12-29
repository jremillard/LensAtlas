# Camera lens, 6 elements, 1 mm, f/2

- lens: US2532752A/example-1
- source: US2532752A
- example: Example 1, page 4 of the PDF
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

A camera lens from the patent "Highly corrected four component objective lens". It has 6 elements
with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1102 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.536 | 0.081 | 1.657 / 51.2 | element 1 |
| 2 | 1.324 | 0.002 | air |  |
| 3 | 0.324 | 0.1 | 1.657 / 51.2 | element 2 |
| 4 | 1.295 | 0.035 | 1.649 / 33.8 | element 3 |
| 5 | 0.217 | 0.308 | air |  |
| 6 | -0.272 | 0.018 | 1.617 / 36.6 | element 4 |
| 7 | 1.079 | 0.1 | 1.657 / 51.2 | element 5 |
| 8 | -0.341 | 0.002 | air |  |
| 9 | 6.473 | 0.064 | 1.67 / 47.2 | element 6 |
| 10 | -0.806 | 0.6035 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02532752-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 4: 1.295 here, 9.00097 there; thickness
  of surface 5: 0.308 here, 0.218002 there; index of surface 6: 1.617 here, 1.64769 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
