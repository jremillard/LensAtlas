# Camera lens, 7 elements, 100 mm, f/1.9

- lens: US2252681A/example-1
- source: US2252681A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High aperture objective". It has 7 elements with spherical surfaces
only. The focal length is 100 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 7.8 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.2 | 11.3 | 1.573 / 57.4 | element 1 |
| 2 | 379.2 | 1.9 | air |  |
| 3 | 42 | 13.9 | 1.611 / 57.2 | element 2 |
| 4 | 214 | 3.7 | 1.605 / 38.2 | element 3 |
| 5 | 24.9 | 17.8 | air |  |
| 6 | -27.4 | 3.7 | 1.689 / 30.9 | element 4 |
| 7 | -73.1 | 7.9 | 1.744 / 45.8 | element 5 |
| 8 | -37.8 | 1.9 | air |  |
| 9 | infinity | 3.8 | 1.689 / 30.9 | element 6 |
| 10 | 60.8 | 12.8 | 1.744 / 45.8 | element 7 |
| 11 | -68.3 | 63.2696 | air | to the image |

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
  `US02252681-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.689 here, 1.69892 there; index of
  surface 9: 1.689 here, 1.69892 there.
