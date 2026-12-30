# Zoom lens, 21 elements, 9.5 to 123.5 mm, f/1.7 to 2.05

- lens: US5583700A/example-1
- source: US5583700A
- example: Example 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 9.5 to 123.5
- f_number: 1.7 to 2.05
- half_field_deg: 30.05 to 2.55
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 21 elements and one
aspheric surface. The focal length is 9.5 to 123.5 mm at f/1.7 to 2.05, with a half field of 30.05
to 2.55 degrees. The table gives 5 positions.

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
| 1 | 9.5 | 1.7 | 30.05 | 0.8 | 34.37 | 10.5 | 8.288695 |
| 2 | 15.2 | not given | not given | 13.33 | 19.86 | 12.48 | 8.292005 |
| 3 | 34.2 | not given | not given | 28.62 | 3.07 | 13.99 | 8.284239 |
| 4 | 102.41 | not given | not given | 40.37 | 0.88 | 4.42 | 8.282756 |
| 5 | 123.5 | 2.05 | 2.55 | 41.46 | 3.16 | 1.06 | 8.261742 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1325.19 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 106.2 | 3.74 | air |  |
| 3 | 202.27 | 9.23 | 1.43496 / 95.1 | element 2 |
| 4 | -140.9 | 0.15 | air |  |
| 5 | 79.68 | 10.83 | 1.49845 / 81.6 | element 3 |
| 6 | -208.3 | 0.15 | air |  |
| 7 | 49.78 | 6.74 | 1.69979 / 55.5 | element 4 |
| 8 | 101.55 | d8 | air |  |
| 9 | 117.03 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 21.59 | 4.03 | air |  |
| 11 | -90.56 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | 86.01 | 4.16 | air |  |
| 13 | -19.32 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 54.23 | 4.42 | 1.85501 / 23.9 | element 8 |
| 15 | -31.98 | d15 | air | asphere |
| 16 | -28.47 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 47.68 | 3.35 | 1.81265 / 25.4 | element 10 |
| 18 | -323.1 | d18 | air |  |
| 19 | infinity | 1.97 | air | stop |
| 20 | 143.46 | 5.63 | 1.72794 / 38 | element 11 |
| 21 | -31.98 | 0.1 | air |  |
| 22 | 84.13 | 6.57 | 1.50014 / 65 | element 12 |
| 23 | -25.3 | 1.4 | 1.88814 / 40.8 | element 13 |
| 24 | -262.85 | 0.1 | air |  |
| 25 | 50.79 | 7.89 | 1.51356 / 51 | element 14 |
| 26 | -23.63 | 1.5 | 1.80811 / 46.6 | element 15 |
| 27 | 89.14 | 20.14 | air |  |
| 28 | 179.23 | 8.06 | 1.48915 / 70.2 | element 16 |
| 29 | -34.74 | 0.15 | air |  |
| 30 | -489.23 | 1.5 | 1.83932 / 37.2 | element 17 |
| 31 | 35.12 | 7.02 | 1.48915 / 70.2 | element 18 |
| 32 | -156.54 | 0.15 | air |  |
| 33 | 201.01 | 6.82 | 1.51314 / 60.5 | element 19 |
| 34 | -39.76 | 1.4 | 1.83932 / 37.2 | element 20 |
| 35 | -57.6 | 0.15 | air |  |
| 36 | 51.2 | 5.29 | 1.48915 / 70.2 | element 21 |
| 37 | -242.74 | 3.4 | air |  |
| 38 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 15 | 0 | -5.03E-11 | 3.197E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.2 | mm | 0.0608 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 34.2 | mm | 0.137 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 102.41 | mm | 0.41 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 123.5 | mm | 0.494 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. All 15 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.43496 is the glass with 1.43385 at
  the d line.
