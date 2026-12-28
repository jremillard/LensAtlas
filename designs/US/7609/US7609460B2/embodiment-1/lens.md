# Zoom lens, 15 elements, 1 to 13.813 mm, f/1.85 to 2.62

- lens: US7609460B2/embodiment-1
- source: US7609460B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 13.813
- f_number: 1.85 to 2.62
- half_field_deg: 32.2 to 2.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 4 aspheric surfaces. The focal length is 1 to 13.813 mm at f/1.85 to 2.62, with a half
field of 32.2 to 2.22 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.853 | 32.195 | 0.263 | 6.132 | 1.668 | 0.333 | 0.245 |
| 2 | 3.757 | 2.357 | 8.189 | 3.845 | 2.55 | 0.762 | 1.239 | 0.245 |
| 3 | 13.813 | 2.615 | 2.2215 | 5.96 | 0.436 | 0.99 | 1.01 | 0.245 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.0283 | 0.253609 | 1.84666 / 23.8 | element 1 |
| 2 | 7.12366 | 0.948169 | 1.6968 / 55.5 | element 2 |
| 3 | -40.8605 | 0.015134 | air |  |
| 4 | 7.01928 | 0.609747 | 1.83481 / 42.7 | element 3 |
| 5 | 23.73248 | d5 | air |  |
| 6 | 22.75719 | 0.122084 | 1.83481 / 42.7 | element 4 |
| 7 | 2.14641 | 0.493531 | air |  |
| 8 | -2.39061 | 0.125971 | 1.83481 / 42.7 | element 5 |
| 9 | 2.39061 | 0.508593 | 1.92286 / 20.9 | element 6 |
| 10 | -19.82495 | d10 | air |  |
| 11 | infinity | 0.345177 | air | stop |
| 12 | 4.46842 | 0.74345 | 1.58313 / 59.5 | element 7, asphere |
| 13 | -7.94988 | d13 | air | asphere |
| 14 | 5.03448 | 0.38507 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -18.87926 | 0.136065 | 1.94595 / 18 | element 9 |
| 16 | 13.16641 | 0.355275 | 1.62041 / 60.3 | element 10 |
| 17 | -4.9662 | d17 | air |  |
| 18 | 21.88344 | 0.136536 | 1.8042 / 46.5 | element 11 |
| 19 | 2.33565 | 0.348071 | air |  |
| 20 | -8.59731 | 0.121068 | 1.6968 / 55.5 | element 12 |
| 21 | 7.44592 | 0.87959 | air |  |
| 22 | 3.88622 | 0.724055 | 1.80139 / 45.5 | element 13, asphere |
| 23 | -3.52609 | 0.151713 | 1.94595 / 18 | element 14 |
| 24 | -7.2514 | 0.458857 | air |  |
| 25 | 8.54931 | 0.387483 | 1.7725 / 49.6 | element 15 |
| 26 | -8.54931 | 0.303048 | air |  |
| 27 | infinity | 0.130148 | 1.5168 / 64.2 |  |
| 28 | infinity | 0.817808 | air |  |
| 29 | infinity | 0.230029 | 1.55232 / 63.4 |  |
| 30 | infinity | 0.211869 | air |  |
| 31 | infinity | 0.151335 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -5.17258E-03 | -2.74903E-04 | 0 | 0 |
| 13 | 0 | -1.38509E-03 | 7.36818E-04 | -2.17753E-04 | 0 |
| 14 | 0 | -7.2988E-03 | 2.09368E-03 | -1.91226E-03 | 7.31208E-04 |
| 22 | 2.754614 | -1.16739E-02 | -1.15376E-03 | -1.21967E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.245 | mm | 0.006 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 3.757 | mm | 0.015 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.245 | mm | 0.006 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 13.813 | mm | 0.0553 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.245 | mm | 0.00691 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07609460-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
