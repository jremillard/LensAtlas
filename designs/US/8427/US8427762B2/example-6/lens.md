# Camera lens, 8 elements, 51.7 mm, f/1.41

- lens: US8427762B2/example-6
- source: US8427762B2
- example: Example 6 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.7
- f_number: 1.41
- half_field_deg: 22.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the optical system". It has 8 elements with spherical surfaces only. The focal length is
51.7 mm at f/1.41.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.128 | 2.61 | 1.8 / 29.8 | element 1 |
| 2 | 140.443 | 0.15 | air |  |
| 3 | 50.901 | 5.25 | 1.59282 / 68.6 | element 2 |
| 4 | 672.458 | 0.15 | air |  |
| 5 | 27.169 | 5.11 | 1.59282 / 68.6 | element 3 |
| 6 | 39.794 | 2.05 | air |  |
| 7 | 107.583 | 1.8 | 1.58144 / 40.8 | element 4 |
| 8 | 19.565 | 6.99 | air |  |
| 9 | infinity | 8.7 | air | stop |
| 10 | -19.019 | 3.48 | 1.84666 / 23.8 | element 5 |
| 11 | -160.342 | 5.98 | 1.7725 / 49.6 | element 6 |
| 12 | -29.577 | 0.15 | air |  |
| 13 | -198.696 | 4.98 | 1.883 / 40.8 | element 7 |
| 14 | -37.98 | 0.15 | air |  |
| 15 | 101.178 | 3.38 | 1.7725 / 49.6 | element 8 |
| 16 | -439.751 | 39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.7 | mm | 0.207 | printed | the lens table of Example 6 |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | the lens table of Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08427762-6.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this angle.
