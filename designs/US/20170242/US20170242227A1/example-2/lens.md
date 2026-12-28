# Zoom lens, 11 elements, 12.464 to 57.784 mm, f/3.62 to 5.85

- lens: US20170242227A1/example-2
- source: US20170242227A1
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.464 to 57.784
- f_number: 3.62 to 5.85
- half_field_deg: 41.68 to 10.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "ZOOM LENS SYSTEM, INTERCHANGEABLE LENS DEVICE AND CAMERA SYSTEM WITH
ZOOM LENS SYSTEM, AND IMAGING APPARATUS WITH ZOOM LENS SYSTEM". It has 11 elements and 5 aspheric
surfaces. The focal length is 12.464 to 57.784 mm at f/3.62 to 5.85, with a half field of 41.68 to
10.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4644 | 3.62207 | 41.6837 | 0.7565 | 26.1 | 1.8729 | 5.7284 | 14.23627 |
| 2 | 26.8412 | 4.74375 | 21.5822 | 7.6661 | 7.693 | 5.217 | 13.1812 | 14.23646 |
| 3 | 57.7842 | 5.84637 | 10.4396 | 35.5513 | 2.709 | 5.6168 | 23.4348 | 14.23623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.9439 | 1.2 | 1.8061 / 33.3 | element 1 |
| 2 | 26.918 | 8 | 1.5168 / 64.2 | element 2 |
| 3 | 268.0757 | d3 | air |  |
| 4 | 74.561 | 1.1 | 1.90366 / 31.3 | element 3 |
| 5 | 11.9 | 5.7413 | air |  |
| 6 | -55.593 | 0.8 | 1.62041 / 60.3 | element 4 |
| 7 | 27.728 | 1.7927 | air |  |
| 8 | 22.824 | 2.1 | 1.94595 / 18 | element 5 |
| 9 | 66.833 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 24.859 | 2.5 | 1.58699 / 59.5 | element 6, asphere |
| 12 | -37.135 | 5.8893 | air |  |
| 13 | 26.541 | 1.66 | 1.5338 / 55.6 | element 7, asphere |
| 14 | -95.2529 | 1 | air | asphere |
| 15 | 117.8516 | 0.6 | 1.738 / 32.3 | element 8 |
| 16 | 9.791 | 3.25 | 1.497 / 81.6 | element 9 |
| 17 | -18.0607 | d17 | air |  |
| 18 | -215.46 | 1.2143 | 1.5338 / 55.6 | element 10, asphere |
| 19 | 11.623 | d19 | air | asphere |
| 20 | -1000 | 4.0445 | 1.51742 / 52.1 | element 11 |
| 21 | -25.0079 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -3.5522E-05 | -1.08362E-06 | 5.77171E-08 | -1.67254E-09 | 1.9013E-11 |
| 13 | 0 | -5.32137E-06 | -5.6696E-07 | 5.95887E-08 | 2.2884E-10 | -3.91081E-11 |
| 14 | 0 | 3.67775E-05 | -3.06523E-06 | 2.38448E-07 | -5.97129E-09 | 3.84009E-11 |
| 18 | 0 | -2.15771E-04 | 5.28419E-06 | -5.21315E-08 | 5.99872E-10 | -2.83037E-11 |
| 19 | 0 | -2.46865E-04 | 3.87923E-06 | 2.22954E-08 | -3.01584E-09 | 3.30166E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4644 | mm | 0.0499 | printed | the lens table of Example 2 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.23627 | mm | 0.0569 | printed | the lens table of Example 2 |
| f_2 | focal length | position 2 | 26.8412 | mm | 0.107 | printed | the lens table of Example 2 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.23646 | mm | 0.0569 | printed | the lens table of Example 2 |
| f_3 | focal length | position 3 | 57.7842 | mm | 0.231 | printed | the lens table of Example 2 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.23623 | mm | 0.0569 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20170242227_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
