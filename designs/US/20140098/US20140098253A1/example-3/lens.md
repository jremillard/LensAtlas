# Zoom lens, 12 elements, 11 mm, f/4

- lens: US20140098253A1/example-3
- source: US20140098253A1
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 4
- half_field_deg: 51.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "ZOOM LENS AND IMAGE-PICKUP APPARATUS". It has 12 elements and 3
aspheric surfaces. The focal length is 11 mm at f/4, with a half field of 51.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.214 | 2.3 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 8.89 | 9.13 | air | asphere |
| 3 | -43.823 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 16.692 | 2.56 | air |  |
| 5 | 24.841 | 3.7 | 1.91082 / 35.3 | element 3 |
| 6 | -110.63 | 19.65 | air |  |
| 7 | -130.232 | 1.28 | 1.6968 / 55.5 | element 4 |
| 8 | -36.876 | 3.5 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 11.211 | 4.49 | 1.51742 / 52.4 | element 5 |
| 11 | -14.765 | 0.8 | 1.883 / 40.8 | element 6 |
| 12 | 14.95 | 0.4 | air |  |
| 13 | 11.819 | 4.14 | 1.53172 / 48.8 | element 7 |
| 14 | -17.101 | 0.67 | air |  |
| 15 | 31.522 | 6.71 | 1.497 / 81.5 | element 8 |
| 16 | -7.227 | 0.67 | 1.854 / 40.4 | element 9 |
| 17 | -26.546 | 1.3 | air | asphere |
| 18 | 43.166 | 0.8 | 1.834 / 37.2 | element 10 |
| 19 | 18.139 | 5.78 | air |  |
| 20 | 62.546 | 6.85 | 1.62588 / 35.7 | element 11 |
| 21 | -12.15 | 1 | 1.83481 / 42.7 | element 12 |
| 22 | -50.363 | 11.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.2514E-05 | -6.3808E-08 | 4.2156E-11 | 1.4451E-13 |
| 2 | -0.47832 | 9.5239E-06 | -6.2835E-08 | 2.4304E-09 | -4.1669E-11 |
| 17 | 0 | 2.6963E-05 | 3.6258E-07 | -5.2493E-09 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.051 | printed | the lens table of Example 3 |
| bf | paraxial focus from the last surface of the table |  | 11.04 | mm | 0.0442 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20140098253_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
