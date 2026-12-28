# Camera lens, 13 elements, 24.54 mm, f/1.45

- lens: US7944625B2/example-3
- source: US7944625B2
- example: Example 3 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.54
- f_number: 1.45
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
having the same". It has 13 elements and 2 aspheric surfaces. The focal length is 24.54 mm at
f/1.45, with a half field of 41.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.588 | 2.9 | 1.83481 / 42.7 | element 1 |
| 2 | 27.134 | 8.59 | air |  |
| 3 | 78.633 | 3.35 | 1.58373 / 59 | element 2 |
| 4 | 26.588 | 6.91 | air | asphere |
| 5 | 104.899 | 5.15 | 1.883 / 40.8 | element 3 |
| 6 | -104.899 | 0.89 | air |  |
| 7 | -72.964 | 2.1 | 1.497 / 81.5 | element 4 |
| 8 | 46.394 | 5.95 | 1.83481 / 42.7 | element 5 |
| 9 | -224.128 | 3.78 | air |  |
| 10 | 37.165 | 6.85 | 1.834 / 37.2 | element 6 |
| 11 | -46.716 | 1.5 | 1.60342 / 38 | element 7 |
| 12 | 19.654 | 5.07 | air |  |
| 13 | -76.688 | 1.3 | 1.65412 / 39.7 | element 8 |
| 14 | 76.688 | 0.2 | air |  |
| 15 | 26.781 | 6.55 | 1.497 / 81.5 | element 9 |
| 16 | -64.437 | 3.4 | air |  |
| 17 | infinity | 6.64 | air | stop |
| 18 | -18.579 | 3.55 | 1.48749 / 70.2 | element 10 |
| 19 | -15.481 | 1.6 | 1.84666 / 23.8 | element 11 |
| 20 | -42.869 | 0.2 | air |  |
| 21 | 103.587 | 8.2 | 1.618 / 63.4 | element 12 |
| 22 | -28.2 | 0.2 | air |  |
| 23 | -116.641 | 6 | 1.851 / 40.4 | element 13, asphere |
| 24 | -33.79 | 38.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.6034E-06 | -8.8149E-09 | 3.9223E-12 | -2.2756E-14 |
| 23 | 0 | -1.1961E-05 | -2.8659E-09 | -7.0647E-12 | -1.3455E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.54 | mm | 0.0982 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 38.48 | mm | 0.154 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07944625-3.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
