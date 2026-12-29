# Camera lens, 11 elements, 50.688 mm

- lens: US20120063011A1/example-1
- source: US20120063011A1
- example: Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.688
- f_number: 3.6
- half_field_deg: 34.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "RETROFOCUS-TYPE WIDE ANGLE LENS AND CAMERA
INCLUDING THE LENS". It has 11 elements with spherical surfaces only. The focal length is 50.688 mm,
with a half field of 34.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.666 | 9.2 | 1.83481 / 42.7 | element 1 |
| 2 | 26.888 | 6.47 | air |  |
| 3 | 85.626 | 6.5 | 1.84666 / 23.9 | element 2 |
| 4 | 26.887 | 8.32 | air |  |
| 5 | 97.855 | 9.89 | 1.883 / 40.8 | element 3 |
| 6 | -45.984 | 10.02 | 1.48749 / 70.2 | element 4 |
| 7 | 33.114 | 9.55 | 1.83481 / 42.7 | element 5 |
| 8 | 73.76 | 1.85 | air |  |
| 9 | -47.229 | 4.89 | 1.62041 / 60.3 | element 6 |
| 10 | -28.844 | 6.75 | air |  |
| 11 | infinity | 7.64 | air | stop |
| 12 | 33.067 | 3.04 | 1.84666 / 23.9 | element 7 |
| 13 | 47.032 | 7.21 | air |  |
| 14 | -175.66 | 1.3 | 1.8 / 29.8 | element 8 |
| 15 | 29.231 | 12.75 | 1.497 / 81.5 | element 9 |
| 16 | -19.077 | 1.63 | 1.70154 / 41.2 | element 10 |
| 17 | -43.882 | 0.2 | air |  |
| 18 | -144.9 | 4.35 | 1.83481 / 42.7 | element 11 |
| 19 | -46.43 | 61.835 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.688 | mm | 0.203 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 61.835 | mm | 0.247 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20120063011_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Aperture: the plots of the patent are labelled with this F-number.
