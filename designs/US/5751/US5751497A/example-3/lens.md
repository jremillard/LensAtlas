# Zoom lens, 20 elements, 10 to 250 mm, f/1.8 to 2.5

- lens: US5751497A/example-3
- source: US5751497A
- example: Example 3, in text.md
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
| 1 | 10 | 1.8 | 28.8 | 0.86 | 132.55 | 2 | 9.688806 |
| 2 | 16 | not given | not given | 34.56 | 95.54 | 5.31 | 9.730502 |
| 3 | 31.62 | not given | not given | 70.11 | 54.85 | 10.45 | 9.781439 |
| 4 | 170 | not given | not given | 116.59 | 3.2 | 15.62 | 9.717552 |
| 5 | 250 | 2.5 | 1.26 | 122.19 | 2.36 | 10.85 | 9.561797 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.57 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 126.54 | 10.14 | air |  |
| 3 | 852.19 | 7.62 | 1.43496 / 95.1 | element 2 |
| 4 | -341.4 | 0.15 | air |  |
| 5 | 119.29 | 17.31 | 1.49845 / 81.6 | element 3 |
| 6 | -346.13 | 0.15 | air |  |
| 7 | 82.75 | 4.95 | 1.69979 / 55.5 | element 4 |
| 8 | 98.9 | d8 | air |  |
| 9 | 51.58 | 1.09 | 1.88814 / 40.8 | element 5 |
| 10 | 20.17 | 5.39 | air |  |
| 11 | -904.89 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | -1554.33 | 3.86 | air | asphere |
| 13 | -24.45 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 22.22 | 7.26 | 1.85501 / 23.9 | element 8 |
| 15 | -90.83 | d15 | air |  |
| 16 | -43.28 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 48.32 | 6.97 | 1.81265 / 25.4 | element 10 |
| 18 | -468.63 | d18 | air |  |
| 19 | infinity | 1.79 | air | stop |
| 20 | -348.81 | 5.71 | 1.72794 / 38 | element 11 |
| 21 | -63.07 | 0.1 | air |  |
| 22 | 48.36 | 15.58 | 1.50014 / 65 | element 12 |
| 23 | -45.84 | 1.4 | 1.88814 / 40.8 | element 13 |
| 24 | -112.26 | 0.1 | air |  |
| 25 | 105.29 | 3.16 | 1.48915 / 70.2 | element 14 |
| 26 | 107.59 | 12.47 | air |  |
| 27 | 48.21 | 11.35 | 1.48915 / 70.2 | element 15 |
| 28 | -85.93 | 0.15 | air |  |
| 29 | -157.51 | 1.5 | 1.83932 / 37.2 | element 16 |
| 30 | 30.02 | 11.53 | 1.48915 / 70.2 | element 17 |
| 31 | -70.68 | 0.15 | air |  |
| 32 | 41.98 | 9.93 | 1.51314 / 60.5 | element 18 |
| 33 | -41 | 1.4 | 1.83932 / 37.2 | element 19 |
| 34 | 121.61 | 0.15 | air |  |
| 35 | 43.59 | 4.91 | 1.48915 / 70.2 | element 20 |
| 36 | 92.49 | 3.4 | air |  |
| 37 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 12 | 0 | -2.723E-08 | 1.812E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 31.62 | mm | 0.126 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 170 | mm | 0.68 | printed | lens table of Example 3 in text.md |
| f_5 | focal length | position 5 | 250 | mm | 1 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: C and D are the terms in h^6 and h^8. The printed depth at 10.30 mm (-9.55 um) confirms
  this.
- Index: the patent does not say for which light it is. All 14 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.43496 is the glass with 1.43385 at
  the d line.
