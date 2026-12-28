# Camera lens, 4 elements, 1 mm, f/2.67

- lens: US2502508A/example-1
- source: US2502508A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.67
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Highly corrected three component optical objectives of large
aperture". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/2.67.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 2. The lens table prints only the whole space. The Zemax file has the
  stop 0.059 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3774 | 0.081 | 1.6225 / 60.4 | element 1 |
| 2 | -6.0607 | 0.109 | air |  |
| 3 | -0.5556 | 0.038 | 1.62266 / 36 | element 2 |
| 4 | 0.303 | 0.114 | air |  |
| 5 | 1.0106 | 0.09 | 1.6138 / 57.5 | element 3 |
| 6 | -0.2334 | 0.03 | 1.51414 / 56.5 | element 4 |
| 7 | -0.5379 | 0.763 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02502508-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.6225 here, 1.62041 there; index of
  surface 3: 1.62266 here, 1.62096 there; index of surface 6: 1.51414 here, 1.50942 there.
