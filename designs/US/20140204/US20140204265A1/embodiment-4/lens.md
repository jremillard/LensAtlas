# Camera lens, 7 elements, 20.42 mm, f/2.89

- lens: US20140204265A1/embodiment-4
- source: US20140204265A1
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.42
- f_number: 2.89
- half_field_deg: 35.98
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "IMAGE PICKUP LENS AND IMAGE PICKUP APPARATUS". It
has 7 elements and 5 aspheric surfaces. The focal length is 20.42 mm at f/2.89, with a half field of
35.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.7 | 1.567 / 42.84 | element 1 |
| 2 | 12.91 | 0.08 | 1.534 / 41.71 | element 2 |
| 3 | 11.31 | 0.9 | air | asphere |
| 4 | 12.47 | 1.62 | 1.804 / 46.5 | element 3 |
| 5 | 249.73 | 1.44 | air |  |
| 6 | infinity | 4.05 | air | stop |
| 7 | -6.02 | 0.75 | 1.689 / 31.16 | element 4, asphere |
| 8 | -15.92 | 0.3 | air | asphere |
| 9 | -29.58 | 3.5 | 1.729 / 54.67 | element 5 |
| 10 | -10.66 | 0.2 | air |  |
| 11 | 22.1 | 3.75 | 1.821 / 42.71 | element 6, asphere |
| 12 | -22.8 | 1.2 | air | asphere |
| 13 | -50.87 | 0.85 | 1.847 / 23.78 | element 7 |
| 14 | 35.79 | 17.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.8544E-05 | -9.2082E-07 | 8.5792E-09 | -4.6597E-11 |
| 7 | -0.6857 | -5.3036E-04 | 2.5638E-05 | 9.0164E-08 | -2.5389E-08 |
| 8 | 0 | -6.8401E-04 | 4.1185E-05 | -8.6459E-07 | 6.1843E-09 |
| 11 | -0.9098 | -2.1495E-04 | 1.8334E-06 | 2.0282E-09 | -6.7158E-11 |
| 12 | 0 | 3.4624E-05 | -1.7483E-06 | 3.5493E-08 | -1.8422E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.42 | mm | 0.0817 | printed | the lens table of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 17.59 | mm | 0.0704 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20140204265_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d12 = 1.2, 2.41.
