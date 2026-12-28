# Camera lens, 6 elements, 100 mm, f/2.5

- lens: US2906174A/example-1
- source: US2906174A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 6 elements with spherical surfaces
only. The focal length is 100 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 6.89 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.35 | 7.46 | 1.6172 / 54 | element 1 |
| 2 | 203.7 | 0.58 | air |  |
| 3 | 34.69 | 12.1 | 1.6228 / 56.9 | element 2 |
| 4 | -889.55 | 3.6 | 1.62045 / 38 | element 3 |
| 5 | 22.85 | 12.89 | air |  |
| 6 | -70.74 | 11.53 | 1.62041 / 60.3 | element 4 |
| 7 | -32.52 | 2.33 | air |  |
| 8 | -22.91 | 2.71 | 1.54869 / 45.4 | element 5 |
| 9 | 110.27 | 14.25 | 1.63854 / 55.5 | element 6 |
| 10 | -33.22 | 64.3254 | air | to the image |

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
  `US02906174-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
