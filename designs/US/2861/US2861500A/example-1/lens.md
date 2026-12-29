# Camera lens, 6 elements, 100 mm, f/1.2

- lens: US2861500A/example-1
- source: US2861500A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Objective lens of extremely high relative aperture". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/1.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: -0.5469 behind surface 10, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.38 | 19.2 | 1.62056 / 60 | element 1 |
| 2 | -200.12 | 0.115 | air |  |
| 3 | -199.89 | 6.6 | 1.61999 / 36.4 | element 2 |
| 4 | 220.4 | 0.666 | air |  |
| 5 | 72.02 | 16.658 | 1.62056 / 60 | element 3 |
| 6 | 108.38 | 0.573 | air |  |
| 7 | 47.96 | 16.658 | 1.65833 / 51 | element 4 |
| 8 | 108.38 | 4.477 | air |  |
| 9 | 371.46 | 11.14 | 1.75524 / 27.6 | element 5 |
| 10 | 30.74 | 16.658 | air |  |
| 11 | 56.7 | 8.901 | 1.74414 / 45 | element 6 |
| 12 | -199.89 | 36.2824 | air | to the image |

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
  `US02861500-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The distance is negative because the stop of the Zemax file is a plane 0.5469 in front of the
  vertex of surface 10. A real diaphragm stands in the air space.
