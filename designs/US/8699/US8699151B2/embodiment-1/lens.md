# Telephoto lens, 16 elements, 294 mm, f/2.88

- lens: US8699151B2/embodiment-1
- source: US8699151B2
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 2.88
- half_field_deg: 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Tamron Co., Ltd. from the patent "Imaging lens". It has 16 elements and one
aspheric surface. The focal length is 294 mm at f/2.88, with a half field of 4.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.873 | 5 | 1.5168 / 64.2 | element 1 |
| 2 | 130.945 | 0.5 | air |  |
| 3 | 100.587 | 19.707 | 1.497 / 81.6 | element 2 |
| 4 | -407.748 | 0.3 | air |  |
| 5 | 127.811 | 11.535 | 1.497 / 81.6 | element 3 |
| 6 | -3470.036 | 2.7 | air |  |
| 7 | -372.417 | 4 | 1.5168 / 64.2 | element 4 |
| 8 | 67.774 | 3.449 | air |  |
| 9 | 85.849 | 15.763 | 1.497 / 81.6 | element 5 |
| 10 | -303.004 | 4 | 1.8061 / 33.3 | element 6 |
| 11 | 303.004 | 0.2 | air |  |
| 12 | 102.623 | 7.114 | 1.84666 / 23.8 | element 7 |
| 13 | 406.606 | 21.677 | air |  |
| 14 | infinity | 12.652 | air |  |
| 15 | 345.746 | 2 | 1.84666 / 23.8 | element 8 |
| 16 | 66.823 | 29.779 | air |  |
| 17 | 92.929 | 4 | 1.58313 / 59.5 | element 9, asphere |
| 18 | 1608.056 | 5 | air |  |
| 19 | 84.455 | 1.7 | 1.90366 / 31.3 | element 10 |
| 20 | 29.625 | 6.684 | 1.48749 / 70.4 | element 11 |
| 21 | -416.181 | 4.395 | air |  |
| 22 | -81.133 | 2 | 1.58313 / 59.5 | element 12, conic |
| 23 | 45.256 | 5.783 | air | conic |
| 24 | infinity | 8.748 | air | stop |
| 25 | 120.487 | 1.9 | 1.84666 / 23.8 | element 13 |
| 26 | 36.921 | 8.887 | 1.8061 / 33.3 | element 14 |
| 27 | -161.596 | 16.221 | air |  |
| 28 | 258.217 | 7.846 | 1.80518 / 25.5 | element 15 |
| 29 | -66.637 | 6.629 | air |  |
| 30 | -72.972 | 1.6 | 1.8042 / 46.5 | element 16 |
| 31 | 916.012 | 8.232 | air |  |
| 32 | infinity | 2 | 1.5168 / 64.2 |  |
| 33 | infinity | 8 | air |  |
| 34 | infinity | 39.8 | air |  |
| 35 | infinity | 2.2 | 1.5168 / 64.2 |  |
| 36 | infinity | 1 | air |  |
| 37 | infinity | 1 | 1.5168 / 64.2 |  |
| 38 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -3.34693 | 5.79748E-07 | 2.89688E-11 |
| 22 | -1.89878 | 0 | 0 |
| 23 | -1.77787 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.147 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08699151-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
