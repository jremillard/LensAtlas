# Wide-angle lens, 16 elements, 17.3 mm, f/4.08

- lens: US8179617B2/example-1
- source: US8179617B2
- example: Example 1 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.3
- f_number: 4.08
- half_field_deg: 59.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Photographic lens and image pickup
apparatus having the same". It has 16 elements and one aspheric surface. The focal length is 17.3 mm
at f/4.08, with a half field of 59.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.032 | 3.5 | 1.78472 / 25.7 | element 1 |
| 2 | 27.725 | 6.93 | air |  |
| 3 | 31.865 | 3.5 | 1.58313 / 59.4 | element 2 |
| 4 | 13.517 | 13.14 | air | asphere |
| 5 | 91.868 | 2.2 | 1.497 / 81.5 | element 3 |
| 6 | 15.964 | 7.78 | air |  |
| 7 | 107.797 | 7.29 | 1.65412 / 39.7 | element 4 |
| 8 | -19.345 | 1.4 | 1.83481 / 42.7 | element 5 |
| 9 | 35.295 | 1.5 | air |  |
| 10 | 44.257 | 6.95 | 1.65412 / 39.7 | element 6 |
| 11 | -13.418 | 1 | 1.7725 / 49.6 | element 7 |
| 12 | -62.398 | 0.6 | air |  |
| 13 | 48.27 | 8 | 1.7495 / 35.3 | element 8 |
| 14 | -73.913 | 5.98 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 33.082 | 2.88 | 1.5927 / 35.3 | element 9 |
| 17 | -68.298 | 0.7 | air |  |
| 18 | -159.71 | 1 | 1.834 / 37.2 | element 10 |
| 19 | 13.505 | 4.58 | 1.56732 / 42.8 | element 11 |
| 20 | -20.235 | 1.15 | air |  |
| 21 | -15.707 | 1 | 1.834 / 37.2 | element 12 |
| 22 | 92.413 | 0.15 | air |  |
| 23 | 37.208 | 4.78 | 1.497 / 81.5 | element 13 |
| 24 | -17.223 | 0.15 | air |  |
| 25 | 323.333 | 1.2 | 1.834 / 37.2 | element 14 |
| 26 | 20.255 | 7.45 | 1.497 / 81.5 | element 15 |
| 27 | -32.065 | 0.15 | air |  |
| 28 | -1491.679 | 1.75 | 1.80518 / 25.4 | element 16 |
| 29 | -136.318 | 52.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.604712 | 2.34342E-07 | -5.84547E-08 | 2.31497E-10 | -8.25084E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.3 | mm | 0.0692 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 52.69 | mm | 0.211 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08179617-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d12 = 0.60, 0.60, 1.09; d14 = 5.98, 5.57, 4.15.
