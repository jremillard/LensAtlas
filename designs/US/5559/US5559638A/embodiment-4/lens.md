# Camera lens, 10 elements, 28.46 mm, f/2.03

- lens: US5559638A/embodiment-4
- source: US5559638A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 28.46
- f_number: 2.03
- half_field_deg: 37.79
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 10
elements and one aspheric surface. The focal length is 28.46 mm at f/2.03, with a half field of
37.79 degrees. The table gives it focused at infinity and at one near distance, to a magnification
of -0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.79 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d11 | d19 |
|---|---|---|---|---|
| 1 | infinity | 1.892 | 2.557 | 36.887576 |
| 2 | 151.12 | 0.499 | 0.5 | 42.037528 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.7514 | 2.26 | 1.804 / 46.57 | element 1 |
| 2 | 24.126 | 7.4835 | air |  |
| 3 | 85.6536 | 3.9 | 1.84666 / 23.78 | element 2 |
| 4 | -194.0425 | d4 | air |  |
| 5 | 37.9213 | 1.9 | 1.60311 / 60.7 | element 3 |
| 6 | 18.2718 | 7.4312 | air |  |
| 7 | -36.9432 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | 124.2881 | 0.15 | air |  |
| 9 | 36.3045 | 6.8998 | 1.804 / 46.57 | element 5 |
| 10 | -27.7305 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -43.5392 | d11 | air |  |
| 12 | 28.7501 | 2.8 | 1.804 / 46.57 | element 7 |
| 13 | 45.4702 | 7.7668 | air |  |
| 14 | infinity | 5.4718 | air | stop |
| 15 | -18.4881 | 2.5828 | 1.84666 / 23.78 | element 8 |
| 16 | -58.2185 | 4.5941 | 1.6968 / 55.52 | element 9 |
| 17 | -21.2134 | 0.15 | air |  |
| 18 | 601.7135 | 3.9998 | 1.816 / 46.62 | element 10 |
| 19 | -50.7445 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 8.7437E-06 | 5.6152E-09 | 6.7629E-11 | -1.6419E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.46 | mm | 0.114 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 4, 11 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints neither the object distance nor the image distance of the near setting. Both
  were calculated from the printed magnification of -1/5.6.
