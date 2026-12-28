# Wide-angle lens, 14 elements, 18.4 mm, f/1.84

- lens: US8867147B2/example-1
- source: US8867147B2
- example: Example 1 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 1.84
- half_field_deg: 50.15
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith and method for manufacturing imaging lens". It has 14 elements and 3 aspheric surfaces.
The focal length is 18.4 mm at f/1.84, with a half field of 50.15 degrees.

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
- Half field: 50.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.119 | 2.5 | 1.6779 / 55.34 | element 1 |
| 2 | 15.5 | 12.56 | air | asphere |
| 3 | 55.93 | 2 | 1.741 / 52.64 | element 2 |
| 4 | 25.916 | 10.96 | air | asphere |
| 5 | -41.336 | 2 | 1.49782 / 82.52 | element 3 |
| 6 | 42.788 | 0.1 | air |  |
| 7 | 39.3 | 6.64 | 1.8044 / 39.58 | element 4 |
| 8 | -166.812 | 1.51 | air |  |
| 9 | 42.931 | 2 | 1.83481 / 42.71 | element 5 |
| 10 | 20 | 8.75 | 1.62374 / 47.04 | element 6 |
| 11 | -81.122 | 0.1 | air |  |
| 12 | 169.295 | 3.24 | 1.5168 / 64.1 | element 7 |
| 13 | 314.929 | 4.14 | air |  |
| 14 | infinity | 5.67 | air | stop |
| 15 | -43.335 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 293.607 | 0.1 | air |  |
| 17 | 43.567 | 4.62 | 1.57099 / 50.8 | element 9 |
| 18 | 118.468 | 0.1 | air |  |
| 19 | 33.408 | 1 | 1.77279 / 49.45 | element 10 |
| 20 | 20 | 10.42 | 1.49782 / 82.52 | element 11 |
| 21 | -161.758 | 1.57 | air |  |
| 22 | 35.268 | 9.59 | 1.49782 / 82.52 | element 12 |
| 23 | -38.947 | 0.1 | air |  |
| 24 | 157.428 | 1 | 1.8061 / 40.92 | element 13, asphere |
| 25 | 20 | 8.77 | 1.58913 / 61.13 | element 14 |
| 26 | -520.433 | 40 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8923 | 6.43851E-06 | -1.03467E-08 | 7.31449E-11 | -1.76329E-13 |
| 4 | -1.5549 | 1.92571E-05 | 2.19908E-08 | -5.95114E-11 | 5.24054E-13 |
| 24 | -191.0565 | -7.21005E-06 | -2.58492E-08 | 3.51696E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 40 | mm | 0.16 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08867147-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d8 = 1.51, 2.35; d13 = 4.14, 3.3.
