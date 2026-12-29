# Camera lens, 11 elements, 7.9 mm, f/3.6

- lens: US7382548B2/example-2
- source: US7382548B2
- example: Example 2 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.9
- f_number: 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Photo Imaging, Inc. from the patent "Variable magnification optical
system". It has 11 elements and 4 aspheric surfaces. The focal length is 7.9 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.349 | 0.73 | 1.97665 / 21.99 | element 1 |
| 2 | -60.669 | 0.15 | air | asphere |
| 3 | 34.14 | 2.459 | 1.8138 / 45.54 | element 2 |
| 4 | -23.271 | 0.5 | air |  |
| 5 | -69.092 | 0.6 | 1.883 / 40.79 | element 3 |
| 6 | 9.582 | 2.052 | air |  |
| 7 | -16.522 | 0.6 | 1.48749 / 70.44 | element 4 |
| 8 | 10.96 | 1.641 | 1.84666 / 23.82 | element 5 |
| 9 | 213.465 | 26.788 | air |  |
| 10 | infinity | 0 | air |  |
| 11 | infinity | 0.6 | air | stop |
| 12 | 7.725 | 4.401 | 1.53573 / 67.42 | element 6 |
| 13 | -182.363 | 0.102 | air |  |
| 14 | 21.482 | 3.203 | 1.497 / 81.61 | element 7 |
| 15 | -13.529 | 0.199 | air |  |
| 16 | -11.093 | 1.565 | 1.86769 / 31.55 | element 8 |
| 17 | 47.544 | 5.5 | air | asphere |
| 18 | 6.395 | 2.011 | 1.84666 / 23.82 | element 9 |
| 19 | 5.394 | 2.303 | air |  |
| 20 | -10.677 | 0.7 | 1.86102 / 28.65 | element 10 |
| 21 | -22.078 | 1.162 | air |  |
| 22 | 88.967 | 6.042 | 1.53048 / 55.72 | element 11, asphere |
| 23 | -6.561 | 3.902 | air | asphere |
| 24 | infinity | 0.8 | 1.54426 / 69.6 |  |
| 25 | infinity | 0.1 | air |  |
| 26 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.3707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.9786E-05 | 9.5591E-08 | -6.326E-10 | 1.1066E-11 |
| 17 | 0 | 4.6121E-04 | 7.451E-06 | 2.3644E-07 | 6.7327E-09 |
| 22 | 0 | -1.4868E-04 | 2.7434E-05 | -3.0181E-07 | 0 |
| 23 | 0 | 1.0728E-03 | 2.1935E-06 | 5.349E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.9 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07382548-2.ZMX` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.8138 here, 1.8155 there; index of
  surface 10: 1.53573 here, 1.5269 there; index of surface 14: 1.86769 here, 1.85025 there; index of
  surface 18: 1.86102 here, 1.85025 there.
- Field: the plots of the patent are labelled up to this height.
