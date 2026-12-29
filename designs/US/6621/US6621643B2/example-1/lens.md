# Zoom lens, 14 elements, 50 mm

- lens: US6621643B2/example-1
- source: US6621643B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 4
aspheric surfaces. The focal length is 50 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.2964 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 52.3479 | 6.8 | 1.64 / 60.09 | element 2 |
| 3 | -11096.962 | 0.1 | air |  |
| 4 | 57.2728 | 3.85 | 1.49782 / 82.52 | element 3 |
| 5 | 232.6502 | 9.21209 | air |  |
| 6 | 113.7061 | 0.05 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 98.4767 | 1.6 | 1.83481 / 42.72 | element 5 |
| 8 | 15.1317 | 4.8 | air |  |
| 9 | -49.006 | 0.9 | 1.7725 / 49.61 | element 6 |
| 10 | 59.9897 | 0.1 | air |  |
| 11 | 25.8325 | 3.5 | 1.80809 / 22.76 | element 7 |
| 12 | -56.8121 | 0.95 | air |  |
| 13 | -25.2334 | 0.9 | 1.7725 / 49.61 | element 8 |
| 14 | 500 | 12.10583 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 24.4453 | 4.3 | 1.49782 / 82.52 | element 9 |
| 17 | -38.9608 | 0.1 | air |  |
| 18 | 23.8212 | 2.05 | 1.49782 / 82.52 | element 10 |
| 19 | 46.3499 | 2.7 | air |  |
| 20 | -24.7866 | 1 | 1.84666 / 23.78 | element 11 |
| 21 | -55.682 | 3.31464 | air |  |
| 22 | 103.4624 | 3.5 | 1.5168 / 64.1 | element 12, asphere |
| 23 | -29.2538 | 0 | air | asphere |
| 24 | infinity | 7.85 | air |  |
| 25 | -311.1355 | 0.2 | 1.55389 / 38.09 | element 13, asphere |
| 26 | -100 | 1.3 | 1.804 / 46.58 | element 14 |
| 27 | 125.3392 | 56.5296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 6 | 5.2788 | -1.1851E-06 | 1.417E-06 | 0 | -9.0614E-09 | -8.3202E-11 | 1.3488E-12 | -3.8798E-15 |
| 22 | -100.9999 | -2.3379E-06 | -1.615E-05 | 0 | -2.1098E-07 | 7.4305E-10 | 1.7382E-11 | 0 |
| 23 | 1.1022 | -3.5074E-06 | -1.2621E-05 | 0 | -5.8347E-08 | -4.5042E-10 | 2.2333E-11 | -3.2891E-15 |
| 25 | 575.7229 | -6.9399E-06 | -3.8277E-05 | 6.5412E-08 | -5.6657E-09 | -7.0116E-10 | 3.7914E-12 | 1.6919E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006621643_Example01_Tale65.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The patent also prints the spaces of the other zoom positions: d5 = 9.21209, 38.15808; d14 =
  12.10583, 0.80311; d21 = 1.46943, 4.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
