# Zoom lens, 21 elements, 10 to 110 mm, f/1.7

- lens: US5583700A/example-6
- source: US5583700A
- example: Example 6, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 10 to 110
- f_number: 1.7
- half_field_deg: 28.8 to 2.86
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 21 elements and one
aspheric surface. The focal length is 10 to 110 mm at f/1.7, with a half field of 28.8 to 2.86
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

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.7 | 28.8 | 0.88 | 48.74 | 1.5 | 8.523082 |
| 2 | 16 | 1.7 | not given | 14.97 | 32.27 | 3.88 | 8.515499 |
| 3 | 33 | 1.7 | not given | 30.4 | 13.86 | 6.86 | 8.517085 |
| 4 | 61 | 1.7 | not given | 39.26 | 4.67 | 7.19 | 8.516394 |
| 5 | 110 | 1.7 | 2.86 | 45.08 | 2.66 | 3.38 | 8.509759 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 924.81 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 95.22 | 6.84 | air |  |
| 3 | 4394.05 | 7.12 | 1.43496 / 95.1 | element 2 |
| 4 | -120.99 | 0.15 | air |  |
| 5 | 84.76 | 14.01 | 1.49845 / 81.6 | element 3 |
| 6 | -139.82 | 0.15 | air |  |
| 7 | 51.07 | 7.78 | 1.69979 / 55.5 | element 4 |
| 8 | 105.33 | d8 | air |  |
| 9 | 91.51 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 18.15 | 3.48 | air |  |
| 11 | -84.71 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | 163.6 | 3.21 | air |  |
| 13 | -17.68 | 0.8 | 1.77621 / 49.6 | element 7, asphere |
| 14 | 33.42 | 5.17 | 1.85501 / 23.9 | element 8 |
| 15 | -38.4 | d15 | air |  |
| 16 | -30.83 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 50.41 | 3.99 | 1.85501 / 23.9 | element 10 |
| 18 | -664.04 | d18 | air |  |
| 19 | infinity | 1.79 | air | stop |
| 20 | -696.1 | 5.33 | 1.72794 / 38 | element 11 |
| 21 | -38.24 | 0.1 | air |  |
| 22 | 92.97 | 8.04 | 1.50014 / 65 | element 12 |
| 23 | -31.74 | 1.4 | 1.88814 / 40.8 | element 13 |
| 24 | -93.14 | 0.1 | air |  |
| 25 | 40.2 | 11.25 | 1.51356 / 51 | element 14 |
| 26 | -33.88 | 1.5 | 1.80811 / 46.6 | element 15 |
| 27 | 177.49 | 13.31 | air |  |
| 28 | 390.8 | 7.79 | 1.48915 / 70.2 | element 16 |
| 29 | -41.4 | 0.15 | air |  |
| 30 | 75.89 | 1.5 | 1.83932 / 37.2 | element 17 |
| 31 | 24.77 | 8.9 | 1.48915 / 70.2 | element 18 |
| 32 | -555.75 | 0.15 | air |  |
| 33 | 158.45 | 6.98 | 1.51314 / 60.5 | element 19 |
| 34 | -40.43 | 1.4 | 1.83932 / 37.2 | element 20 |
| 35 | -308.63 | 0.15 | air |  |
| 36 | 51.08 | 6.78 | 1.48915 / 70.2 | element 21 |
| 37 | -86.52 | 3.4 | air |  |
| 38 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 13 | 0 | -4.468E-10 | 1.526E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 33 | mm | 0.132 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 61 | mm | 0.244 | printed | lens table of Example 6 in text.md |
| f_5 | focal length | position 5 | 110 | mm | 0.44 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. All 15 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.43496 is the glass with 1.43385 at
  the d line.
