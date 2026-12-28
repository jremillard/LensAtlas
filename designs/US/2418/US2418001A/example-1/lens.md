# Camera lens, 4 elements, 1 mm, f/2.5

- lens: US2418001A/example-1
- source: US2418001A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective". It has 4 elements with spherical surfaces only.
The focal length is 1 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.01178 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4765 | 0.1078 | 1.738 / 53.5 | element 1 |
| 2 | infinity | 0.0843 | air |  |
| 3 | -0.676 | 0.0196 | 1.651 / 33.5 | element 2 |
| 4 | 1.0685 | 0.0216 | air |  |
| 5 | 1.602 | 0.0127 | 1.651 / 33.5 | element 3 |
| 6 | 0.5027 | 0.098 | air |  |
| 7 | 2.001 | 0.0735 | 1.738 / 53.5 | element 4 |
| 8 | -0.5581 | 0.7851 | air | to the image |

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
  `US02418001-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.651 here, 1.64831 there; index of
  surface 5: 1.651 here, 1.61272 there.
