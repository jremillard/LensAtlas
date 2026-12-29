# Zoom lens, 16 elements, 28.89 to 131.14 mm, f/3.6 to 5.75

- lens: US6061180A/example-1
- source: US6061180A
- example: Example 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.89 to 131.14
- f_number: 3.6 to 5.75
- half_field_deg: 36.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements and one
aspheric surface. The focal length is 28.89 to 131.14 mm at f/3.6 to 5.75. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d17 | d20 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.89 | 3.6 | 36.9 | 2 | 11.4 | 8.9 | 0.8 | 1.8 | 12.5 | 40.0657 |
| 2 | 50 | 4.36 | 23.4 | 13.78 | 6.97 | 6.29 | 3.41 | 3.74 | 7.95 | 48.0326 |
| 3 | 131.14 | 5.75 | 9.3 | 33.5 | 1.4 | 2.34 | 7.36 | 5.9 | 1.84 | 55.9337 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.994 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 53.844 | 8 | 1.6968 / 55.5 | element 2 |
| 3 | 459.765 | 0.2 | air |  |
| 4 | 47.062 | 6.2 | 1.713 / 53.8 | element 3 |
| 5 | 123.091 | d5 | air |  |
| 6 | 96.212 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 14.259 | 5.8 | air |  |
| 8 | -68.032 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 52.671 | 0.2 | air |  |
| 10 | 24.884 | 4.6 | 1.84666 / 23.8 | element 6 |
| 11 | -49.424 | 0.3 | air |  |
| 12 | -38.098 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | 67.11 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 26.756 | 1 | 1.84666 / 23.8 | element 8 |
| 16 | 15.78 | 5 | 1.60311 / 60.7 | element 9 |
| 17 | -39.386 | d17 | air |  |
| 18 | 28.082 | 3.9 | 1.51742 / 52.4 | element 10 |
| 19 | -28.52 | 1 | 1.83481 / 42.7 | element 11 |
| 20 | 1182.852 | d20 | air |  |
| 21 | -51.345 | 3.2 | 1.80518 / 25.4 | element 12 |
| 22 | -15.219 | 1 | 1.70154 / 41.2 | element 13 |
| 23 | 50.487 | d23 | air |  |
| 24 | 101.396 | 3.5 | 1.72342 / 38 | element 14 |
| 25 | -118.885 | 0.2 | air |  |
| 26 | 57.922 | 7.8 | 1.58313 / 59.4 | element 15 |
| 27 | -23.956 | 2 | air | asphere |
| 28 | -25.378 | 1.8 | 1.84666 / 23.8 | element 16 |
| 29 | -197.498 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | 0 | 1.29656E-05 | 1.07517E-08 | -3.30087E-11 | 8.80605E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.89 | mm | 0.116 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 131.14 | mm | 0.525 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006061180_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
