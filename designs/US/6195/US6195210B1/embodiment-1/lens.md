# Zoom lens, 5 elements, 39.188 to 73.621 mm

- lens: US6195210B1/embodiment-1
- source: US6195210B1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.188 to 73.621
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Image pickup lens system and camera
equipped with the same". It has 5 elements and 2 aspheric surfaces. The focal length is 39.188 to
73.621 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.188 | not given | not given | 10.5 | 10.1828 |
| 2 | 56.886 | not given | not given | 4.68 | 27.8457 |
| 3 | 73.621 | not given | not given | 1.75 | 44.5585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.899 | 1.59 | 1.49241 / 57.66 | element 1 |
| 2 | 32.414 | 1.33 | air | asphere |
| 3 | 298.073 | 1.09 | 1.58144 / 40.75 | element 2 |
| 4 | 9.773 | 12.16 | 1.51823 / 58.9 | element 3 |
| 5 | -12.945 | 0.62 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -56.016 | 2.46 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -48.938 | 6.96 | air |  |
| 9 | -9.995 | 1.92 | 1.52542 / 55.78 | element 5 |
| 10 | -39.286 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 14.976 | 6.36154E-05 | -3.23522E-07 | 3.00462E-08 | -3.06289E-10 |
| 7 | 42.031 | 9.08647E-05 | 1.20246E-07 | 1.76842E-08 | -1.21194E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.188 | mm | 0.157 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 56.886 | mm | 0.228 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 73.621 | mm | 0.294 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06195210-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
