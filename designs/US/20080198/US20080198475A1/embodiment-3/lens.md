# Zoom lens, 21 elements, 24.7 mm, f/2.88

- lens: US20080198475A1/embodiment-3
- source: US20080198475A1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.7
- f_number: 2.88
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 21
elements and 2 aspheric surfaces. The focal length is 24.7 mm at f/2.88, with a half field of 41.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 504.081 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 71.854 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 71.854 | 7.7 | 1.83481 / 42.72 | element 3 |
| 4 | 584.881 | 0.15 | air |  |
| 5 | 50.971 | 6.5 | 1.83481 / 42.72 | element 4 |
| 6 | 117.843 | 2.778 | air |  |
| 7 | 98.067 | 1.25 | 1.7725 / 49.36 | element 5, asphere |
| 8 | 16.107 | 9.33 | air |  |
| 9 | -30.479 | 1 | 1.8042 / 46.5 | element 6 |
| 10 | 73.121 | 0.29 | air |  |
| 11 | 49.985 | 6.96 | 1.84666 / 23.78 | element 7 |
| 12 | -43.586 | 2.66 | air |  |
| 13 | -19.82 | 1 | 1.7725 / 49.62 | element 8 |
| 14 | -34.419 | 15.202 | air |  |
| 15 | infinity | 1.7 | air | stop |
| 16 | 44.559 | 1 | 1.883 / 40.8 | element 9 |
| 17 | 22.781 | 0.01 | 1.514 / 42.83 | element 10 |
| 18 | 22.781 | 8.54 | 1.72 / 50.34 | element 11 |
| 19 | -90.909 | 0.15 | air |  |
| 20 | 141.075 | 3.06 | 1.83481 / 42.72 | element 12 |
| 21 | -154.416 | 2.02 | air |  |
| 22 | -46.164 | 1.1 | 1.90366 / 31.32 | element 13 |
| 23 | -191.269 | 8.124 | air |  |
| 24 | 36.148 | 7.7 | 1.497 / 81.61 | element 14 |
| 25 | -52.812 | 0.25 | air |  |
| 26 | 66.234 | 4.2 | 1.497 / 81.61 | element 15 |
| 27 | -84.106 | 0.76 | air |  |
| 28 | -100 | 0.95 | 1.90366 / 31.32 | element 16 |
| 29 | 73.539 | 0.01 | 1.514 / 42.83 | element 17 |
| 30 | 73.539 | 8.1 | 1.48749 / 70.44 | element 18 |
| 31 | -23.33 | 0.01 | 1.514 / 42.83 | element 19 |
| 32 | -23.33 | 1.45 | 1.7725 / 49.36 | element 20 |
| 33 | 296.121 | 5 | air | asphere |
| 34 | -61.29 | 3.88 | 1.834 / 37.34 | element 21 |
| 35 | -32.148 | 36.8251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | 1.2736009E-05 | -6.7365016E-09 | -7.1808301E-11 | 7.8825874E-13 | -2.6948768E-15 | 3.7189316E-18 |
| 33 | 0 | 1.7495023E-05 | 3.8801483E-09 | -1.1234198E-10 | 1.0535738E-12 | -4.6012946E-15 | 7.3037374E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7 | mm | 0.0988 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20080198475_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The patent also prints the spaces of the other zoom positions: d6 = 2.778, 12.92, 26.688; d14 =
  15.202, 7.708, 1; d23 = 8.124, 3.25, 0.5.
