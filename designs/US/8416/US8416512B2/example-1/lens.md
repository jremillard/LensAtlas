# Camera lens, 11 elements, 24.68 mm, f/1.45

- lens: US8416512B2/example-1
- source: US8416512B2
- example: Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.68
- f_number: 1.45
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, imaging optical apparatus and
digital equipment". It has 11 elements and 2 aspheric surfaces. The focal length is 24.68 mm at
f/1.45, with a half field of 41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.795 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.552 | 2.309 | 1.834 / 37.34 | element 1 |
| 2 | 23.396 | 8.028 | air |  |
| 3 | 32.895 | 1.5 | 1.7725 / 49.36 | element 2 |
| 4 | 23 | 20 | air | asphere |
| 5 | 51.669 | 4.591 | 1.84666 / 23.78 | element 3 |
| 6 | -677.204 | 4.817 | air |  |
| 7 | 250 | 1.25 | 1.497 / 81.61 | element 4 |
| 8 | 32.503 | 4.396 | air |  |
| 9 | 30.409 | 8.367 | 1.741 / 52.6 | element 5 |
| 10 | -91.336 | 0.15 | air |  |
| 11 | 506.247 | 5 | 1.6968 / 55.46 | element 6 |
| 12 | -37.12 | 1.25 | 1.71736 / 29.5 | element 7 |
| 13 | 50.451 | 3.493 | air |  |
| 14 | infinity | 5.528 | air | stop |
| 15 | -22.37 | 1.285 | 1.72825 / 28.32 | element 8 |
| 16 | 51.961 | 4.984 | 1.7725 / 49.36 | element 9 |
| 17 | -53.166 | 2.039 | air | asphere |
| 18 | 378.927 | 6.15 | 1.59319 / 67.9 | element 10 |
| 19 | -32.179 | 0.15 | air |  |
| 20 | -57.983 | 3.904 | 1.72916 / 54.67 | element 11 |
| 21 | -30.636 | 37.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.3708 | -1.555746E-06 | -1.3939289E-08 | 2.748501E-11 | -6.5858662E-14 | 0 | 0 |
| 17 | 0 | 1.9281313E-05 | 1.5786425E-08 | -4.7525462E-12 | -5.1366647E-14 | -1.6907605E-16 | 3.729434E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.68 | mm | 0.0987 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 37.85 | mm | 0.151 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08416512-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 3.994, 0.534.
