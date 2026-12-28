# Camera lens, 8 elements, 51.5 mm, f/1.45

- lens: US8953093B2/embodiment-1
- source: US8953093B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 1.45
- half_field_deg: 23.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 2 aspheric surfaces. The focal length is 51.5 mm at f/1.45, with a half field of 23.41
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.162 | 6.056 | 1.834805 / 42.7 | element 1 |
| 2 | -235.242 | 0.598 | air |  |
| 3 | -151.479 | 1.3 | 1.592703 / 35.4 | element 2 |
| 4 | 35 | 2 | air |  |
| 5 | 28.841 | 7.657 | 1.851348 / 40.1 | element 3, asphere |
| 6 | -198.594 | 1.2 | 1.61293 / 37 | element 4 |
| 7 | 25.666 | 14.067 | air |  |
| 8 | infinity | 6.004 | air | stop |
| 9 | -22.734 | 1.582 | 1.64769 / 33.8 | element 5 |
| 10 | 26.722 | 9 | 1.883 / 40.8 | element 6 |
| 11 | -56.939 | 0.2 | air |  |
| 12 | 222.462 | 2.466 | 1.71736 / 29.5 | element 7 |
| 13 | 34.696 | 6.815 | 1.801387 / 45.4 | element 8 |
| 14 | -50.857 | 35.998 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.02E-06 | -1.4E-09 | 1.13E-12 | -1.33E-15 |
| 14 | -1.0388 | 6.69E-06 | -1.24E-09 | 2.47E-11 | -3.41E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 35.998 | mm | 0.144 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08953093-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
