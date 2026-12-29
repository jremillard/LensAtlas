# Camera lens, 9 elements, 85 mm, f/1.24

- lens: US8427762B2/example-1
- source: US8427762B2
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.24
- half_field_deg: 14.28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the optical system". It has 9 elements and one aspheric surface. The focal length is 85 mm
at f/1.24.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.365 | 3.5 | 1.84666 / 23.9 | element 1 |
| 2 | 151.535 | 0.15 | air |  |
| 3 | 69.419 | 11.83 | 1.56907 / 71.3 | element 2 |
| 4 | 351.642 | 0.15 | air |  |
| 5 | 46.412 | 18 | 1.56907 / 71.3 | element 3, asphere |
| 6 | 194.777 | 0.5 | air |  |
| 7 | 260.486 | 6.15 | 1.78472 / 25.7 | element 4 |
| 8 | 27.078 | 10.38 | air |  |
| 9 | infinity | 8.55 | air | stop |
| 10 | -31.709 | 2.7 | 1.72047 / 34.7 | element 5 |
| 11 | 68.553 | 10.47 | 1.83481 / 42.7 | element 6 |
| 12 | -47.485 | 0.15 | air |  |
| 13 | 257.579 | 4.9 | 1.883 / 40.8 | element 7 |
| 14 | -100.054 | 1 | air |  |
| 15 | 571.442 | 1.8 | 1.65412 / 39.7 | element 8 |
| 16 | 50.418 | 6.7 | 1.804 / 46.6 | element 9 |
| 17 | 2016.573 | 39.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.12513E-07 | -9.79428E-11 | 5.86614E-14 | -9.26299E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 39.13 | mm | 0.157 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08427762-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this angle.
