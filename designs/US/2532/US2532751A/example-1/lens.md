# Camera lens, 6 elements, 1 mm, f/2

- lens: US2532751A/example-1
- source: US2532751A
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

A camera lens from the patent "Highly corrected objective having two inner divergent meniscus
components between collective components". It has 6 elements with spherical surfaces only. The focal
length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.152 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.578 | 0.088 | 1.617 / 55 | element 1 |
| 2 | 1.896 | 0.003 | air |  |
| 3 | 0.351 | 0.125 | 1.611 / 57.2 | element 2 |
| 4 | infinity | 0.038 | 1.605 / 38 | element 3 |
| 5 | 0.216 | 0.282 | air |  |
| 6 | -0.272 | 0.038 | 1.605 / 38 | element 4 |
| 7 | infinity | 0.109 | 1.62 / 60.3 | element 5 |
| 8 | -0.352 | 0.003 | air |  |
| 9 | 5.902 | 0.069 | 1.62 / 60.3 | element 6 |
| 10 | -0.635 | 0.6328 | air | to the image |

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
  `US02532751-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
