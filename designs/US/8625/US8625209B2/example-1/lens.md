# Camera lens, 10 elements, 40 mm, f/2.88

- lens: US8625209B2/example-1
- source: US8625209B2
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.88
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 10 elements and 2 aspheric surfaces.
The focal length is 40 mm at f/2.88, with a half field of 19.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.6812 | 6 | 1.79504 / 28.69 | element 1 |
| 2 | 50.7289 | 1 | air |  |
| 3 | 52.2884 | 2 | 1.743997 / 44.78 | element 2 |
| 4 | 13.4073 | 5 | air |  |
| 5 | -2376.0313 | 1.5 | 1.620411 / 60.29 | element 3 |
| 6 | 34.7824 | 1 | air | asphere |
| 7 | 28.2031 | 3 | 1.62299 / 58.22 | element 4 |
| 8 | 307.4304 | 5.9024 | air |  |
| 9 | -149.4637 | 5 | 1.7725 / 49.61 | element 5, asphere |
| 10 | -12.4323 | 2 | 1.66446 / 35.91 | element 6 |
| 11 | 224.4871 | 13.66598 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -54.2954 | 3 | 1.5168 / 64.12 | element 7 |
| 14 | -26.6795 | 0.2717 | air |  |
| 15 | 89.5597 | 4 | 1.49782 / 82.56 | element 8 |
| 16 | -36.6907 | 9.1262 | air |  |
| 17 | 32.7548 | 1.5 | 1.75692 / 31.59 | element 9 |
| 18 | 22.7451 | 2.5 | air |  |
| 19 | -253.5488 | 3.5 | 1.48749 / 70.45 | element 10 |
| 20 | -51.9404 | 39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2.6658 | -3.28165E-05 | -1.03604E-07 | 6.06737E-10 | -5.08467E-12 |
| 9 | 121.722 | -3.31295E-05 | 7.94669E-08 | -2.33348E-09 | 1.71099E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08625209-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 1, 9.04786, 16.11885; d11 = 13.66598, 8.22807, 4.50274.
