# Zoom lens, 20 elements, 10 to 170 mm, f/1.8

- lens: US5751497A/example-8
- source: US5751497A
- example: Example 8, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 10 to 170
- f_number: 1.8
- half_field_deg: 28.8 to 1.85
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 20 elements and one
aspheric surface. The focal length is 10 to 170 mm at f/1.8, with a half field of 28.8 to 1.85
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d38 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.8 | 28.8 | 1.06 | 109.81 | 1.5 | 10.0109 |
| 2 | 16 | 1.8 | not given | 31.49 | 76.48 | 4.39 | 10.015096 |
| 3 | 40 | 1.8 | not given | 72.53 | 30.19 | 9.64 | 10.013927 |
| 4 | 90 | 1.8 | not given | 95.4 | 6.68 | 10.28 | 10.010873 |
| 5 | 170 | 1.8 | 1.855 | 107.29 | 2.08 | 3 | 10.004274 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 878.09 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 197.5 | 7.33 | air |  |
| 3 | 1079.4 | 9.55 | 1.43496 / 95.1 | element 2 |
| 4 | -259.01 | 0.15 | air |  |
| 5 | 152.27 | 14.44 | 1.49845 / 81.6 | element 3 |
| 6 | -374.62 | 0.15 | air |  |
| 7 | 106.12 | 6.47 | 1.69979 / 55.5 | element 4 |
| 8 | 181.12 | d8 | air |  |
| 9 | 62.4 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 28.87 | 6.99 | air |  |
| 11 | -133.04 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | -362.12 | 4.31 | air |  |
| 13 | -35.76 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 32.31 | 6.57 | 1.85501 / 23.9 | element 8 |
| 15 | -198.2 | d15 | air | asphere |
| 16 | -45.72 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 34.09 | 4.66 | 1.81265 / 25.4 | element 10 |
| 18 | 1107.18 | d18 | air |  |
| 19 | infinity | 3 | air | stop |
| 20 | -245.1 | 3.82 | 1.72794 / 38 | element 11 |
| 21 | -58.56 | 0.1 | air |  |
| 22 | 72.48 | 8.08 | 1.48915 / 70.2 | element 12 |
| 23 | -30.74 | 1.4 | 1.83932 / 37.2 | element 13 |
| 24 | -169.98 | 0.1 | air |  |
| 25 | 57.84 | 5.33 | 1.48915 / 70.2 | element 14 |
| 26 | 3334.59 | 19.36 | air |  |
| 27 | 3092.49 | 4.84 | 1.48915 / 70.2 | element 15 |
| 28 | -75.38 | 0.15 | air |  |
| 29 | -1677.98 | 1.15 | 1.83932 / 37.2 | element 16 |
| 30 | 38.96 | 7.85 | 1.48915 / 70.2 | element 17 |
| 31 | -69.6 | 0.15 | air |  |
| 32 | 91.81 | 6.86 | 1.51314 / 60.5 | element 18 |
| 33 | -49.43 | 1.4 | 1.83932 / 37.2 | element 19 |
| 34 | -96.69 | 0.15 | air |  |
| 35 | 46.6 | 4.59 | 1.48915 / 70.2 | element 20 |
| 36 | 119 | 3.4 | air |  |
| 37 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 15 | 0 | 1.034E-11 | -3.98E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | lens table of Example 8 in text.md |
| f_4 | focal length | position 4 | 90 | mm | 0.36 | printed | lens table of Example 8 in text.md |
| f_5 | focal length | position 5 | 170 | mm | 0.68 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: D and E are the terms in h^8 and h^10. The printed depth at 10.84 mm (1.08 um) confirms
  this.
- Index: the patent does not say for which light it is. All 13 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.43496 is the glass with 1.43385 at
  the d line.
