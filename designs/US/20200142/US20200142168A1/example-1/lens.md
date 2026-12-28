# Zoom lens, 21 elements, 24.8 to 67.85 mm, f/2.92

- lens: US20200142168A1/example-1
- source: US20200142168A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 67.85
- f_number: 2.92
- half_field_deg: 21.25 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "VARIABLE MAGNIFICATION OPTICAL SYSTEM, OPTICAL APPARATUS, AND METHOD
FOR MANUFACTURING VARIABLE MAGNIFICATION OPTICAL SYSTEM". It has 21 elements and 4 aspheric
surfaces. The focal length is 24.8 to 67.85 mm at f/2.92, with a half field of 21.25 to 8.6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 20, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d18 | d20 | d30 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 2.92 | 21.25 | 48.945 | 1.802 | 2.088 | 17.692 | 41.035 |
| 2 | 50.01 | 2.92 | 11.35 | 10.93 | 17.931 | 4.668 | 7.68 | 48.522 |
| 3 | 67.85 | 2.92 | 8.6 | 1.902 | 29.439 | 3.62 | 1.492 | 55.686 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.85638 | 2.9 | 1.74389 / 49.5 | element 1 |
| 2 | 29.6367 | 15.36 | air | asphere |
| 3 | -197.50816 | 0.2 | 1.56093 / 36.6 | element 2, asphere |
| 4 | -169.39125 | 2.1 | 1.804 / 46.6 | element 3 |
| 5 | 60.51496 | 0.15 | air |  |
| 6 | 52.85097 | 5.6 | 2.001 / 29.1 | element 4 |
| 7 | 146.47986 | d7 | air |  |
| 8 | 148.41161 | 3 | 1.59349 / 67 | element 5 |
| 9 | -517.10678 | 0.1 | air |  |
| 10 | 49.87002 | 3.5 | 1.59349 / 67 | element 6 |
| 11 | 157.3519 | 4.762 | air |  |
| 12 | 87.49334 | 4.8 | 1.59349 / 67 | element 7 |
| 13 | -132.224 | 1.5 | 1.90366 / 31.3 | element 8 |
| 14 | 45.76622 | 1.64 | air |  |
| 15 | 78.93526 | 4.45 | 1.7725 / 49.6 | element 9 |
| 16 | -176.75459 | 7.735 | air |  |
| 17 | 57.14809 | 5.3 | 1.816 / 46.6 | element 10 |
| 18 | -583.40702 | d18 | air |  |
| 19 | infinity | 1.2 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -141.85186 | 1.2 | 1.804 / 46.6 | element 11 |
| 22 | 33.20059 | 4.36 | air |  |
| 23 | -33.72704 | 1.2 | 1.603 / 65.4 | element 12 |
| 24 | -60.0953 | 0.1 | air |  |
| 25 | 65.48868 | 3.15 | 1.84666 / 23.8 | element 13 |
| 26 | -127.25009 | 1.25 | air |  |
| 27 | -119.24441 | 1.1 | 1.59349 / 67 | element 14 |
| 28 | 67.70394 | 1.15 | air |  |
| 29 | 62.368 | 2.1 | 1.80518 / 25.5 | element 15 |
| 30 | 107.42 | d30 | air |  |
| 31 | 119.87584 | 4.7 | 1.55332 / 71.7 | element 16, asphere |
| 32 | -115.00129 | 0.1 | air |  |
| 33 | 71.95116 | 1.4 | 1.83481 / 42.7 | element 17 |
| 34 | 38.488 | 6.8 | 1.59319 / 67.9 | element 18 |
| 35 | -237.01429 | 0.28 | air |  |
| 36 | 43.00799 | 9.5 | 1.49782 / 82.6 | element 19 |
| 37 | -42.999 | 1.4 | 1.80518 / 25.5 | element 20 |
| 38 | 98.941 | 4.6 | 1.6935 / 53.3 | element 21 |
| 39 | 462.40647 | d39 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 2.2151E-06 | 2.5769E-09 | -6.015E-12 | 1.092E-14 | -7.29E-18 |
| 3 | 0 | -3.8343E-07 | 7.9334E-10 | -3.5363E-12 | 5.0812E-15 | -3.4337E-18 |
| 31 | 0 | 4.8089E-06 | 5.0698E-10 | -2.7314E-12 | -7.7815E-16 | 0 |
| 39 | 0 | 7.5654E-06 | -9.886E-10 | 5.6174E-12 | -8.0775E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.035 | mm | 0.164 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 50.01 | mm | 0.2 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.522 | mm | 0.194 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 67.85 | mm | 0.271 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.686 | mm | 0.223 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20200142168_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
