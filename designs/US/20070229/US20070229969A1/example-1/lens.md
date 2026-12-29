# Zoom lens, 18 elements, 16.4 mm, f/3.61

- lens: US20070229969A1/example-1
- source: US20070229969A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.4
- f_number: 3.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable-magnification optical system". It has 18
elements and 2 aspheric surfaces. The focal length is 16.4 mm at f/3.61.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.2.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 800.109 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 71.245 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 71.245 | 6.748 | 1.835 / 42.98 | element 3 |
| 4 | -1157.957 | 0.15 | air |  |
| 5 | 54.727 | 4.937 | 1.835 / 42.98 | element 4 |
| 6 | 126.408 | 1.834 | air |  |
| 7 | 110.474 | 1.25 | 1.76743 / 49.48 | element 5, asphere |
| 8 | 12.655 | 7.351 | air |  |
| 9 | -28.246 | 2.19 | 1.80518 / 25.46 | element 6 |
| 10 | -18.235 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | -18.235 | 1 | 1.883 / 40.8 | element 8 |
| 12 | 118.256 | 0.915 | air |  |
| 13 | 48.829 | 3.562 | 1.76182 / 26.61 | element 9 |
| 14 | -27.195 | 1.773 | air |  |
| 15 | -18.148 | 1.2 | 1.883 / 40.8 | element 10 |
| 16 | -34.493 | 16.744 | air |  |
| 17 | infinity | 0.852 | air | stop |
| 18 | 29.796 | 1 | 1.835 / 42.98 | element 11 |
| 19 | 17.086 | 0.01 | 1.514 / 42.83 | element 12 |
| 20 | 17.086 | 4.024 | 1.56883 / 56.04 | element 13 |
| 21 | -1654.917 | 10.106 | air |  |
| 22 | 16.419 | 6.949 | 1.5168 / 64.2 | element 14 |
| 23 | -52.956 | 0.98 | air |  |
| 24 | -591.972 | 1.685 | 1.76743 / 49.48 | element 15 |
| 25 | 45.56 | 2.536 | air | asphere |
| 26 | -772.135 | 1.4 | 1.90366 / 31.32 | element 16 |
| 27 | 21.847 | 0.01 | 1.514 / 42.83 | element 17 |
| 28 | 21.847 | 6.748 | 1.5168 / 64.2 | element 18 |
| 29 | -21.845 | 37.2581 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 2.383E-05 | -5.0335E-08 | 1.7795E-10 | -6.5132E-13 | 1.6069E-15 |
| 25 | 0 | 5.4171E-05 | 1.3027E-07 | -1.4452E-10 | 6.9268E-12 | 2.553E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.4 | mm | 0.0656 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20070229969_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
