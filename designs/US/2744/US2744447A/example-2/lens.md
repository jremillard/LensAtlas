# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US2744447A/example-2
- source: US2744447A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective comprising four air spaced meniscus shaped
components". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.1482 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.333306 | 0.07434 | 1.62041 / 60.3 | element 1 |
| 2 | 0.837244 | 0.00095 | air |  |
| 3 | 0.305737 | 0.0629 | 1.76182 / 26.5 | element 2 |
| 4 | 0.211827 | 0.23825 | air |  |
| 5 | -0.222767 | 0.01334 | 1.71736 / 29.5 | element 3 |
| 6 | 1.769465 | 0.09196 | 1.691 / 54.8 | element 4 |
| 7 | -0.316935 | 0.00095 | air |  |
| 8 | -2.928237 | 0.06099 | 1.7552 / 27.5 | element 5 |
| 9 | -0.528266 | 0.73487 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 0.73487 | mm | 0.006 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02744447-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
