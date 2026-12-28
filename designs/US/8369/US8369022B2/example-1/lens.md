# Zoom lens, 8 elements, 3.805 to 10.46 mm, f/2.88 to 5.01

- lens: US8369022B2/example-1
- source: US8369022B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.805 to 10.46
- f_number: 2.88 to 5.01
- half_field_deg: 19.13 to 8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable magnification optical system,
image pickup device and digital apparatus". It has 8 elements and 4 aspheric surfaces. The focal
length is 3.805 to 10.46 mm at f/2.88 to 5.01, with a half field of 19.13 to 8 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.805 | 2.875 | 19.127 | 0.6 | 5.503 | 3.258 | 0.902 | 0.4998 |
| 2 | 6.317 | 3.872 | 12.702 | 1.386 | 2.461 | 3.421 | 2.994 | 0.4993 |
| 3 | 10.46 | 5.013 | 8.0015 | 0.6 | 0.5 | 4.693 | 4.47 | 0.4975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.721 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 3.949 | 1.433 | air |  |
| 3 | infinity | 5.452 | 1.84666 / 23.78 |  |
| 4 | infinity | d4 | air |  |
| 5 | -16.659 | 0.6 | 1.7725 / 49.65 | element 2 |
| 6 | 4.547 | 0.918 | 1.92286 / 20.88 | element 3 |
| 7 | 17.317 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.715 | 1.695 | 1.58311 / 59.46 | element 4, asphere |
| 10 | -6.965 | 0.1 | air | asphere |
| 11 | 12.801 | 1.391 | 1.497 / 81.61 | element 5 |
| 12 | -6.327 | 0.6 | 1.834 / 37.35 | element 6 |
| 13 | 3.667 | 2.148 | 1.497 / 81.61 | element 7 |
| 14 | -4.136 | d14 | air |  |
| 15 | -2.786 | 0.6 | 1.53048 / 55.72 | element 8, asphere |
| 16 | -9.115 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | -1.0044E-03 | -1.2825E-03 | 9.2072E-04 | -3.6873E-04 | 7.663E-05 | -6.5788E-06 |
| 10 | 0 | 2.8567E-03 | -1.5447E-03 | 1.1243E-03 | -4.3896E-04 | 8.6612E-05 | -6.9291E-06 |
| 15 | 0 | 6.3242E-03 | 5.0424E-04 | -1.0047E-04 | 6.9088E-05 | -1.3025E-05 | 3.6981E-07 |
| 16 | 0 | 8.2108E-04 | 2.542E-06 | -9.3843E-06 | -3.4472E-06 | 2.8546E-06 | -4.5345E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.805 | mm | 0.0152 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 6.317 | mm | 0.0253 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 10.46 | mm | 0.0418 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08369022-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 12: 6.327 here, 6.237 there.
