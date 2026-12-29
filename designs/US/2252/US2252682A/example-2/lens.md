# Camera lens, 7 elements, 100 mm, f/1.5

- lens: US2252682A/example-2
- source: US2252682A
- example: Example 2, page 4 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 7 elements with spherical surfaces
only. The focal length is 100 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 10 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.7 | 12.9 | 1.617 / 55 | element 1 |
| 2 | 505 | 0.1 | air |  |
| 3 | 37.5 | 15.7 | 1.541 / 59.9 | element 2 |
| 4 | infinity | 3.9 | 1.649 / 33.8 | element 3 |
| 5 | 26.3 | 16 | air |  |
| 6 | -43.5 | 3.5 | 1.516 / 64 | element 4 |
| 7 | 196 | 3.9 | 1.72 / 29.3 | element 5 |
| 8 | 44.8 | 13.3 | 1.744 / 45.8 | element 6 |
| 9 | -65.4 | 6.3 | air |  |
| 10 | 89 | 5.3 | 1.617 / 55 | element 7 |
| 11 | infinity | 49.2691 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02252682-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.409). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the text only says that lenses of this kind cover over 22 degrees from the axis.
