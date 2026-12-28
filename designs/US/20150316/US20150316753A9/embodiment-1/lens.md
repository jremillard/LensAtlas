# Zoom lens, 9 elements, 16.48 to 48.5 mm, f/3.61 to 5.77

- lens: US20150316753A9/embodiment-1
- source: US20150316753A9
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 3.61 to 5.77
- half_field_deg: 46 to 16.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "ZOOM LENS AND IMAGING APPARATUS". It has 9 elements
and 6 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/3.61 to 5.77, with a half field
of 46 to 16.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.61 | 46 | 23.043 | 3.325 | 3.775 | 13.817 |
| 2 | 28.2 | 4.77 | 27.66 | 10.23 | 4.565 | 5.594 | 20.784 |
| 3 | 48.5 | 5.77 | 16.19 | 0.8 | 9.669 | 6.41 | 26.837 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.566 | 1.08 | 1.883 / 40.8 | element 1 |
| 2 | 12.058 | 4 | air | asphere |
| 3 | 19.766 | 2.018 | 2.00272 / 19.32 | element 2 |
| 4 | 32.048 | d4 | air |  |
| 5 | 13.01 | 2.283 | 1.6935 / 53.2 | element 3, asphere |
| 6 | 199 | 1.5 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 11.062 | 3.353 | 1.497 / 81.61 | element 4 |
| 9 | -31.892 | 0.7 | 1.834 / 37.34 | element 5 |
| 10 | 8.85 | 1.526 | air |  |
| 11 | 15.567 | 2.5 | 1.48749 / 70.44 | element 6 |
| 12 | -34.265 | 0.5 | air |  |
| 13 | 24.398 | 1.601 | 1.48749 / 70.44 | element 7 |
| 14 | -351.765 | d14 | air |  |
| 15 | -24.72 | 0.79 | 1.6968 / 55.46 | element 8 |
| 16 | 30.038 | d16 | air | asphere |
| 17 | 93.933 | 2.19 | 1.8061 / 40.73 | element 9, asphere |
| 18 | -60.132 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.083258 | -1.2058E-05 | -3.9503E-07 | 3.1552E-09 | -2.6164E-11 |
| 5 | 0 | -6.3285E-06 | -5.1744E-07 | 1.0598E-08 | -2.0601E-10 |
| 6 | 0 | 2.3738E-06 | -2.1246E-07 | 6.8489E-10 | -7.7144E-11 |
| 16 | -0.890962 | 6.1843E-05 | -2.7882E-07 | -1.0586E-09 | 1.0602E-11 |
| 17 | 0 | -8.8132E-05 | 7.6707E-07 | -8.7771E-09 | 7.0405E-11 |
| 18 | 0 | -9E-05 | 6.3117E-07 | -8.4535E-09 | 6.5005E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.817 | mm | 0.0553 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 28.2 | mm | 0.113 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.784 | mm | 0.0831 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.837 | mm | 0.107 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20150316753_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 13.9412), `bf_3`
  (calculated 26.6689). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
