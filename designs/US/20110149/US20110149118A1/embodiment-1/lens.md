# Zoom lens, 12 elements, 18.55 to 53.4 mm

- lens: US20110149118A1/embodiment-1
- source: US20110149118A1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 53.4
- f_number: not given
- half_field_deg: 38.81 to 14.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Zoom Lens and Photographing
Apparatus". It has 12 elements and one aspheric surface. The focal length is 18.55 to 53.4 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.55 | not given | 38.81 | 0.861 | 15.335 | 4.196 | 4.53 | 20.963 |
| 2 | 28 | not given | 26.62 | 9.606 | 9.047 | 4.585 | 3.323 | 28.475 |
| 3 | 53.4 | not given | 14.53 | 23.813 | 2.38 | 5.838 | 1.93 | 43.026 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.409 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 35.337 | 6.5 | 1.6968 / 55.46 | element 2 |
| 3 | 312.4 | d3 | air |  |
| 4 | 79.275 | 1.25 | 1.713 / 53.94 | element 3 |
| 5 | 10.946 | 7.1 | air |  |
| 6 | -61.407 | 2.1 | 1.6968 / 55.46 | element 4 |
| 7 | 23.884 | 0.27 | air |  |
| 8 | 18 | 3.8 | 1.80518 / 25.46 | element 5 |
| 9 | 63.286 | d9 | air |  |
| 10 | 37.784 | 2 | 1.60311 / 60.69 | element 6 |
| 11 | -45.794 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 13.511 | 3.35 | 1.48749 / 70.44 | element 7 |
| 14 | -37.908 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 95.533 | 3.84 | air |  |
| 16 | -306.745 | 1.75 | 1.70154 / 41.15 | element 9 |
| 17 | -18.178 | 0.55 | 1.63854 / 55.45 | element 10 |
| 18 | 38.555 | d18 | air |  |
| 19 | 30.717 | 3.25 | 1.58313 / 59.46 | element 11 |
| 20 | -27.831 | 1.51 | air | asphere |
| 21 | -23.23 | 1.8 | 1.80611 / 40.73 | element 12 |
| 22 | -84.987 | d22 | air |  |
| 23 | infinity | 2.24 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 20 | 0 | 7.44814E-05 | 4.32792E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.1 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20110149118_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
