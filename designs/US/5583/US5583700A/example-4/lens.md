# Zoom lens, 20 elements, 10 to 250 mm, f/1.8 to 2.5

- lens: US5583700A/example-4
- source: US5583700A
- example: Example 4, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 10 to 250
- f_number: 1.8 to 2.5
- half_field_deg: 28.8 to 1.26
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 20 elements and one
aspheric surface. The focal length is 10 to 250 mm at f/1.8 to 2.5, with a half field of 28.8 to
1.26 degrees. The table gives 5 positions.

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
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d38 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.8 | 28.8 | 2.48 | 117.72 | 8 | 10.018219 |
| 2 | 16 | not given | not given | 35.02 | 82.39 | 10.79 | 10.019332 |
| 3 | 31.62 | not given | not given | 69.69 | 43.74 | 14.77 | 10.016641 |
| 4 | 170 | not given | not given | 116.37 | 1.73 | 10.1 | 10.018981 |
| 5 | 250 | 2.5 | 1.26 | 121.55 | 5.07 | 1.58 | 10.00835 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2410.58 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 237.1 | 8.99 | air |  |
| 3 | -4779.95 | 10.96 | 1.43496 / 95.1 | element 2 |
| 4 | -197.31 | 0.15 | air |  |
| 5 | 160.9 | 14.57 | 1.49845 / 81.6 | element 3 |
| 6 | -564.41 | 0.15 | air |  |
| 7 | 108.51 | 7.14 | 1.69979 / 55.5 | element 4 |
| 8 | 187.46 | d8 | air |  |
| 9 | 64.67 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 28.76 | 7.4 | air |  |
| 11 | -150.75 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | -293.88 | 4.55 | air |  |
| 13 | -36.26 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 34.15 | 6.98 | 1.85501 / 23.9 | element 8 |
| 15 | -163.75 | d15 | air | asphere |
| 16 | -45.1 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 34.51 | 4.75 | 1.81265 / 25.4 | element 10 |
| 18 | 1631.97 | d18 | air |  |
| 19 | infinity | 1.94 | air | stop |
| 20 | -255.8 | 4.17 | 1.72794 / 38 | element 11 |
| 21 | -60.57 | 0.1 | air |  |
| 22 | 82.07 | 8.89 | 1.48915 / 70.2 | element 12 |
| 23 | -33.6 | 1.4 | 1.83932 / 37.2 | element 13 |
| 24 | -153.09 | 0.1 | air |  |
| 25 | 59.05 | 5.89 | 1.48915 / 70.2 | element 14 |
| 26 | 5032.81 | 19.17 | air |  |
| 27 | 709.25 | 5.24 | 1.48915 / 70.2 | element 15 |
| 28 | -76.03 | 0.15 | air |  |
| 29 | -1979.45 | 1.5 | 1.83932 / 37.2 | element 16 |
| 30 | 39.25 | 8.26 | 1.48915 / 70.2 | element 17 |
| 31 | -71.46 | 0.15 | air |  |
| 32 | 72.55 | 7.78 | 1.51314 / 60.5 | element 18 |
| 33 | -44.13 | 1.4 | 1.83932 / 37.2 | element 19 |
| 34 | -108.98 | 0.15 | air |  |
| 35 | 56.56 | 4 | 1.48915 / 70.2 | element 20 |
| 36 | 89.1 | 3.4 | air |  |
| 37 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 15 | 0 | -5.784E-12 | 1.859E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 31.62 | mm | 0.126 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 170 | mm | 0.68 | printed | lens table of Example 4 in text.md |
| f_5 | focal length | position 5 | 250 | mm | 1 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. All 13 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.43496 is the glass with 1.43385 at
  the d line.
