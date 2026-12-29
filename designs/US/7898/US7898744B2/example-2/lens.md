# Camera lens, 12 elements, 58 mm, f/2.88

- lens: US7898744B2/example-2
- source: US7898744B2
- example: Example 2 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58
- f_number: 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Close-up lens, imaging apparatus, and method for
focusing close-up lens". It has 12 elements and 2 aspheric surfaces. The focal length is 58 mm at
f/2.88.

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
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.8358 | 1.3514 | 1.8044 / 39.57 | element 1 |
| 2 | 25.1596 | 3.1598 | air | asphere |
| 3 | 50.568 | 3.089 | 1.63854 / 55.48 | element 2 |
| 4 | 726.7885 | 0.0997 | air |  |
| 5 | 61.6542 | 2.8959 | 1.834807 / 42.71 | element 3 |
| 6 | -213.335 | 2.62569 | air |  |
| 7 | 114.0007 | 1.2549 | 1.51612 / 64.03 | element 4 |
| 8 | 21.4584 | 5.2 | air | asphere |
| 9 | -25.9781 | 1.8341 | 1.62004 / 36.3 | element 5 |
| 10 | 45.0791 | 6.2262 | 1.883 / 40.77 | element 6 |
| 11 | -31.6859 | 12.29619 | air |  |
| 12 | infinity | 23.27238 | air | stop |
| 13 | 279.333 | 3.089 | 1.49782 / 82.56 | element 7 |
| 14 | -45.865 | 0.0483 | air |  |
| 15 | 55.7141 | 4.5852 | 1.603 / 65.47 | element 8 |
| 16 | -42.3441 | 1.1584 | 1.84666 / 23.78 | element 9 |
| 17 | -171.5862 | 4.49094 | air |  |
| 18 | 202.8956 | 1.1584 | 1.80518 / 25.43 | element 10 |
| 19 | 30.8234 | 1.641 | air |  |
| 20 | 90.5377 | 1.2549 | 1.801 / 34.96 | element 11 |
| 21 | 18.9814 | 5.9849 | 1.84666 / 23.78 | element 12 |
| 22 | 242.9593 | 37.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -6.3148 | 5.5804E-05 | -1.4307E-07 | 5.0263E-10 | -7.7598E-13 |
| 8 | 1.1218 | -2.6928E-05 | -9.4708E-08 | 9.7003E-11 | -2.5636E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58 | mm | 0.232 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 37.45 | mm | 0.15 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007898744_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d6 = 2.62569, 6.63506, 13.83349; d11 = 12.29619, 8.28682, 1.08839; d12 = 23.27238,
  12.33659, 1.87196; d17 = 4.49094, 15.4281, 25.89136.
- Field: the plots of the patent are labelled up to this height.
