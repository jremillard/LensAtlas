# Camera lens, 7 elements, 100 mm, f/2.5

- lens: US2771817A/example-1
- source: US2771817A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Seven-element gauss type objective comprising two negative meniscus
components enclosed by two positive components". It has 7 elements with spherical surfaces only. The
focal length is 100 mm at f/2.5, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 8.3 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.3 | 4.57 | 1.7551 / 47.2 | element 1 |
| 2 | 85.63 | 0.87 | air |  |
| 3 | 38.47 | 6.36 | 1.734 / 51 | element 2 |
| 4 | 289.2 | 3.48 | 1.617 / 36.6 | element 3 |
| 5 | 26.79 | 16.3 | air |  |
| 6 | -28.8 | 1.98 | 1.689 / 30.9 | element 4 |
| 7 | 365.9 | 6.01 | 1.7767 / 44.7 | element 5 |
| 8 | -36 | 4.11 | air |  |
| 9 | -282.9 | 3.5 | 1.8804 / 41.1 | element 6 |
| 10 | -68.09 | 1.1 | air |  |
| 11 | -47.89 | 2.33 | 1.8037 / 41.8 | element 7 |
| 12 | -60.87 | 73.0026 | air | to the image |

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
  `US02771817-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 11: 1.8037 here, 1.79952 there.
