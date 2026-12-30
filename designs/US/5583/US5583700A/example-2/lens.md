# Zoom lens, 21 elements, 9.5 to 133 mm, f/1.7 to 2.05

- lens: US5583700A/example-2
- source: US5583700A
- example: Example 2, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 9.5 to 133
- f_number: 1.7 to 2.05
- half_field_deg: 30.05 to 2.37
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 21 elements and one
aspheric surface. The focal length is 9.5 to 133 mm at f/1.7 to 2.05, with a half field of 30.05 to
2.37 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 1.7 | 30.05 | 1.97 | 47.43 | 1.5 | 8.254966 |
| 2 | 15.2 | not given | not given | 16.12 | 31.07 | 3.71 | 8.263367 |
| 3 | 35.15 | not given | not given | 33.51 | 10.57 | 6.81 | 8.258502 |
| 4 | 110.58 | not given | not given | 46.77 | 1 | 3.13 | 8.275028 |
| 5 | 133 | 2.05 | 2.37 | 48.05 | 1.85 | 0.99 | 8.286048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1703.75 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 106.53 | 6.44 | air |  |
| 3 | 763.82 | 8.23 | 1.43496 / 95.1 | element 2 |
| 4 | -122.79 | 0.15 | air |  |
| 5 | 92.73 | 13.31 | 1.49845 / 81.6 | element 3 |
| 6 | -146.48 | 0.15 | air |  |
| 7 | 48.6 | 7.2 | 1.69979 / 55.5 | element 4 |
| 8 | 91.04 | d8 | air |  |
| 9 | 115.1 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 18.7 | 3.64 | air |  |
| 11 | -56.81 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | 98 | 4.04 | air |  |
| 13 | -14.32 | 0.8 | 1.77621 / 49.6 | element 7, asphere |
| 14 | 138.11 | 4.74 | 1.85501 / 23.9 | element 8 |
| 15 | -23.37 | d15 | air |  |
| 16 | -31.46 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 40.12 | 4.27 | 1.85501 / 23.9 | element 10 |
| 18 | 1585.12 | d18 | air |  |
| 19 | infinity | 1.81 | air | stop |
| 20 | -518.14 | 5.19 | 1.72794 / 38 | element 11 |
| 21 | -36.89 | 0.1 | air |  |
| 22 | 94.66 | 7.82 | 1.50014 / 65 | element 12 |
| 23 | -30.42 | 1.4 | 1.88814 / 40.8 | element 13 |
| 24 | -101.62 | 0.1 | air |  |
| 25 | 39.37 | 10.42 | 1.51356 / 51 | element 14 |
| 26 | -33.16 | 1.5 | 1.80811 / 46.6 | element 15 |
| 27 | 277.25 | 13.95 | air |  |
| 28 | 1015.97 | 7.37 | 1.48915 / 70.2 | element 16 |
| 29 | -41.9 | 0.15 | air |  |
| 30 | 68.12 | 1.5 | 1.83932 / 37.2 | element 17 |
| 31 | 24.32 | 8.68 | 1.48915 / 70.2 | element 18 |
| 32 | -1018.3 | 0.15 | air |  |
| 33 | 101.48 | 6.81 | 1.51314 / 60.5 | element 19 |
| 34 | -39.46 | 1.4 | 1.83932 / 37.2 | element 20 |
| 35 | -1105.61 | 0.15 | air |  |
| 36 | 56.41 | 6.45 | 1.48915 / 70.2 | element 21 |
| 37 | -66.16 | 3.4 | air |  |
| 38 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 13 | 0 | 9.659E-10 | -6.497E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.2 | mm | 0.0608 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 35.15 | mm | 0.141 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 110.58 | mm | 0.442 | printed | lens table of Example 2 in text.md |
| f_5 | focal length | position 5 | 133 | mm | 0.532 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. All 15 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.43496 is the glass with 1.43385 at
  the d line.
