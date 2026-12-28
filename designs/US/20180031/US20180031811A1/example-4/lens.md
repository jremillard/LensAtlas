# Telephoto lens, 17 elements, 587.8 mm, f/4.08

- lens: US20180031811A1/example-4
- source: US20180031811A1
- example: Example 4 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 587.8
- f_number: 4.08
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens from the patent "OPTICAL SYSTEM, OPTICAL DEVICE, AND METHOD FOR ADJUSTING OPTICAL
SYSTEM". It has 17 elements with spherical surfaces only. The focal length is 587.8 mm at f/4.08,
with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.095 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1200.5127 | 5 | 1.5168 / 63.88 | element 1 |
| 2 | 1199.6476 | 1 | air |  |
| 3 | 225 | 16.4 | 1.43385 / 95.25 | element 2 |
| 4 | -1939.6468 | 80 | air |  |
| 5 | 161.4252 | 16.6 | 1.43385 / 95.25 | element 3 |
| 6 | -625.3189 | 2.15 | air |  |
| 7 | -566.2858 | 6 | 1.61266 / 44.46 | element 4 |
| 8 | 350.3515 | 104.8 | air |  |
| 9 | 70.3762 | 3.5 | 1.7725 / 49.62 | element 5 |
| 10 | 47.5154 | 10.8 | 1.49782 / 82.57 | element 6 |
| 11 | 243.3331 | 17.545 | air |  |
| 12 | infinity | 3 | 1.92286 / 20.88 | element 7 |
| 13 | -206.782 | 2.5 | 1.83481 / 42.73 | element 8 |
| 14 | 82.7523 | 45.385 | air |  |
| 15 | infinity | 13.2 | air | stop |
| 16 | 125.8462 | 1.8 | 1.90265 / 35.73 | element 9 |
| 17 | 46.604 | 6 | 1.59319 / 67.9 | element 10 |
| 18 | -146.6583 | 10 | air |  |
| 19 | -252.0989 | 3.2 | 1.78472 / 25.72 | element 11 |
| 20 | -68.001 | 2 | 1.49782 / 82.57 | element 12 |
| 21 | 67.9727 | 1.7 | air |  |
| 22 | infinity | 1.8 | 1.816 / 46.59 | element 13 |
| 23 | 75.4444 | 4.5 | air |  |
| 24 | 46.959 | 7.4 | 1.61266 / 44.46 | element 14 |
| 25 | -46.959 | 1.15 | air |  |
| 26 | -46.224 | 1.7 | 1.92286 / 20.88 | element 15 |
| 27 | -75.1558 | 7.4 | air |  |
| 28 | -59.2874 | 2.45 | 1.59319 / 67.9 | element 16 |
| 29 | 42.619 | 1.95 | air |  |
| 30 | 51.7215 | 5.4 | 1.67003 / 47.14 | element 17 |
| 31 | -154.5582 | 6.15 | air |  |
| 32 | infinity | 1.5 | 1.5168 / 63.88 |  |
| 33 | infinity | 75.12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 587.8 | mm | 2.35 | printed | the lens table of Example 4 |
| bf | paraxial focus from the last surface of the table |  | 75.12 | mm | 0.3 | printed | the lens table of Example 4 |
| ih | image height of the chief ray, magnitude | 2.095 deg | 21.6 | mm | 0.432 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20180031811_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d11 = 17.545, 33.104; d14 = 45.385, 29.826.
