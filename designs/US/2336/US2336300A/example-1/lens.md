# Camera lens, 6 elements, 100 mm, f/2.7

- lens: US2336300A/example-1
- source: US2336300A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens". It has 6 elements with spherical surfaces only. The focal
length is 100 mm at f/2.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.7 behind surface 7, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39 | 6.5 | 1.62 / 60.4 | element 1 |
| 2 | 201.8 | 0.2 | air |  |
| 3 | 103.6 | 2 | 1.617 / 38.5 | element 2 |
| 4 | 27 | 7.5 | 1.744 / 45.7 | element 3 |
| 5 | 194.6 | 2 | air |  |
| 6 | -132.2 | 1.9 | 1.605 / 43.6 | element 4 |
| 7 | 28.9 | 10.7 | air |  |
| 8 | 1290 | 2 | 1.523 / 50.9 | element 5 |
| 9 | 38.5 | 8 | 1.62 / 60.4 | element 6 |
| 10 | -62.2 | 73.3 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 73.3 | mm | 0.293 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02336300-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.617 here, 1.62045 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.413), `bf`
  (calculated 73.7833). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
- Field: the text only says that lenses of this kind cover about 25 degrees or more from the axis.
