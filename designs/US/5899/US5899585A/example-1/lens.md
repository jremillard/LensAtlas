# Zoom lens, 10 elements, 28.98 to 77.08 mm, f/3.46 to 5.88

- lens: US5899585A/example-1
- source: US5899585A
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 77.08
- f_number: 3.46 to 5.88
- half_field_deg: 36.74 to 15.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact wide-angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 28.98 to 77.08 mm at f/3.46 to 5.88, with
a half field of 36.74 to 15.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 28.98 | 3.46 | 36.745 | 32.88 | 3.01 | 37.7245 |
| 2 | 50 | 4.51 | 23.4 | 11.61 | 17.95 | 37.7019 |
| 3 | 77.08 | 5.88 | 15.68 | 1.31 | 37.21 | 37.6252 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.525 | 2.7 | 1.51633 / 64.1 | element 1 |
| 2 | 689.019 | 0.15 | air |  |
| 3 | 57.304 | 1.5 | 1.70154 / 41.2 | element 2 |
| 4 | 17.459 | 9.79 | air |  |
| 5 | -64.591 | 1.3 | 1.62299 / 58.2 | element 3 |
| 6 | 54.489 | 0.17 | air |  |
| 7 | 31.274 | 3.82 | 1.76182 / 26.5 | element 4 |
| 8 | 160.062 | d8 | air |  |
| 9 | 32.699 | 2.98 | 1.63854 / 55.4 | element 5 |
| 10 | -89.601 | 0.99 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 22.321 | 2.17 | 1.66672 / 48.3 | element 6 |
| 13 | 58.77 | 0.98 | air |  |
| 14 | -122.838 | 10.46 | 1.78472 / 25.7 | element 7 |
| 15 | 17.636 | 0.89 | air |  |
| 16 | 34.854 | 2.67 | 1.58144 / 40.8 | element 8 |
| 17 | -37.818 | d17 | air |  |
| 18 | -64.438 | 1.3 | 1.63854 / 55.4 | element 9 |
| 19 | 83.202 | 1.94 | air |  |
| 20 | -709.402 | 2.77 | 1.66672 / 48.3 | element 10 |
| 21 | -42.415 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 77.08 | mm | 0.308 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005899585_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
