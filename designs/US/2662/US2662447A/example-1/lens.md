# Camera lens, 8 elements, 100 mm, f/1.5

- lens: US2662447A/example-1
- source: US2662447A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 8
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

A camera lens from the patent "Modified gauss-type high-speed photographic objective with
anastigmatic flattened field". It has 8 elements with spherical surfaces only. The focal length is
100 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.45 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.48 | 3.74 | 1.61959 / 60.5 | element 1 |
| 2 | 143.31 | 1.87 | air |  |
| 3 | 66.5 | 3.44 | 1.72713 / 28.4 | element 2 |
| 4 | 41.41 | 15.74 | 1.61966 / 55 | element 3 |
| 5 | 196.91 | 0.28 | air |  |
| 6 | 41.41 | 11.79 | 1.70329 / 41.1 | element 4 |
| 7 | 159.87 | 1.55 | air |  |
| 8 | 196.91 | 3.35 | 1.54826 / 45.8 | element 5 |
| 9 | 25.02 | 20.71 | air |  |
| 10 | -30.09 | 2 | 1.64819 / 33.7 | element 6 |
| 11 | infinity | 10.31 | 1.61959 / 60.5 | element 7 |
| 12 | -41.41 | 0.37 | air |  |
| 13 | 288.32 | 7.45 | 1.69347 / 53.5 | element 8 |
| 14 | -61.82 | 66.602 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 66.602 | mm | 0.266 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02662447-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.70329 here, 1.70154 there.
