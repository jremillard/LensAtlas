# Camera lens, 5 elements, 1 mm, f/1

- lens: US2012822A/example-1
- source: US2012822A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens for photographic and like purposes". It has 5 elements with
spherical surfaces only. The focal length is 1 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.2174 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2147 | 0.0881 | 1.6135 / 59.4 | element 1 |
| 2 | 3.107 | 0.005 | air |  |
| 3 | 0.7327 | 0.0838 | 1.6135 / 59.4 | element 2 |
| 4 | 1.1855 | 0.005 | air |  |
| 5 | 0.5042 | 0.337 | 1.6062 / 59.8 | element 3 |
| 6 | -1.0516 | 0.0339 | 1.6945 / 30.7 | element 4 |
| 7 | 0.2903 | 0.2294 | air |  |
| 8 | 0.5939 | 0.1372 | 1.6135 / 59.4 | element 5 |
| 9 | -1.9062 | 0.3218 | air | to the image |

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
  `US02012822-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.6945 here, 1.69892 there.
