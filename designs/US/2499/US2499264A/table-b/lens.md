# Camera lens, 5 elements, 1 mm, f/2

- lens: US2499264A/table-b
- source: US2499264A
- example: Table B, page 3 of the PDF
- type: camera lens
- elements: 5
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

A camera lens from the patent "Large aperture spherically corrected objective having two outer
positive components and two inner negative meniscus components with one cemented surface". It has 5
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1389 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5373 | 0.1166 | 1.691 / 54.8 | element 1 |
| 2 | 1.547 | 0 | air |  |
| 3 | 0.2505 | 0.1049 | 1.613 / 57.6 | element 2 |
| 4 | 0.5793 | 0.0152 | 1.7 / 30.3 | element 3 |
| 5 | 0.1964 | 0.2788 | air |  |
| 6 | -0.2153 | 0.0912 | 1.613 / 36.9 | element 4 |
| 7 | -0.3187 | 0 | air |  |
| 8 | 2.99 | 0.142 | 1.621 / 60.3 | element 5 |
| 9 | -0.5782 | 0.4434 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table B |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02499264-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.7 here, 1.7 there.
