# Zoom lens, 8 elements, 6.454 to 18.62 mm, f/3.22 to 6.03

- lens: US7339744B2/embodiment-1
- source: US7339744B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.454 to 18.62
- f_number: 3.22 to 6.03
- half_field_deg: 31.8 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Electronic imaging apparatus". It has 8
elements and 5 aspheric surfaces. The focal length is 6.454 to 18.62 mm at f/3.22 to 6.03, with a
half field of 31.8 to 10.7 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 6.454 | 3.22 | 31.8 | 13.61 | 3 | 2.73 |
| 2 | 10.602 | 4.4 | 19.15 | 8.07 | 3.09 | 8.18 |
| 3 | 18.62 | 6.03 | 10.7 | 2 | 9.8 | 7.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67.1 | 1.2 | 1.81474 / 37.03 | element 1 |
| 2 | 9.884 | 1.5 | air | asphere |
| 3 | infinity | 7.3 | 1.804 / 46.57 |  |
| 4 | infinity | 0.8 | air |  |
| 5 | 12.008 | 1 | 1.72916 / 54.68 | element 2 |
| 6 | 7.519 | 1.69 | 1.84666 / 23.78 | element 3 |
| 7 | 12.236 | d7 | air |  |
| 8 | infinity | 0.7 | air | stop |
| 9 | 10.781 | 2.43 | 1.58913 / 61.25 | element 4, asphere |
| 10 | -10.394 | 0.1 | air | asphere |
| 11 | 8.942 | 3.05 | 1.816 / 46.62 | element 5 |
| 12 | -8.006 | 0.73 | 1.90366 / 31.31 | element 6 |
| 13 | 5.267 | d13 | air |  |
| 14 | 11.734 | 1.2 | 1.6516 / 58.55 | element 7 |
| 15 | 6.22 | d15 | air |  |
| 16 | 23.546 | 2.7 | 1.52542 / 55.78 | element 8, asphere |
| 17 | -9.313 | 1.4 | air | asphere |
| 18 | infinity | 0.88 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.89 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.313E-04 | 2.97528E-05 | -2.75471E-06 | 1.20347E-07 | -2.02603E-09 |
| 9 | 0 | -7.58378E-04 | -5.07344E-05 | 1.8646E-06 | -3.68215E-07 | 0 |
| 10 | 0 | -3.63767E-04 | -4.26261E-05 | 4.29324E-07 | -1.75891E-07 | 0 |
| 16 | 0 | -6.23936E-04 | 1.37158E-04 | -1.02433E-05 | 2.65418E-07 | 0 |
| 17 | 0 | -1.64033E-04 | 8.38956E-05 | -2.36184E-06 | -2.1426E-07 | 9.65083E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.454 | mm | 0.0258 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.62 | mm | 0.006 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 10.602 | mm | 0.0424 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.62 | mm | 0.006 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 18.62 | mm | 0.0745 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.62 | mm | 0.00931 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07339744-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 0.596587), `bf_2`
  (calculated 0.581613), `bf_3` (calculated 0.561992). A number in the table or the printed value
  may be misprinted, or it is rounded differently.
