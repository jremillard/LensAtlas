# Zoom lens, 20 elements, 10 to 170 mm, f/1.8

- lens: US5583700A/example-7
- source: US5583700A
- example: Example 7 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 10 to 170
- f_number: 1.8
- half_field_deg: 28.8 to 1.855
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 20 elements and 1 aspheric
surface. The focal length is 10 to 170 mm at f/1.8, with a half field of 28.8 to 1.855 degrees. The
table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d38 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.8 | 28.8 | 3.05 | 127.65 | 1.5 | 10.01185 |
| 2 | 16 | not given | not given | 35.62 | 91.55 | 5.03 | 10.01527 |
| 3 | 40 | not given | not given | 78.99 | 40.9 | 12.31 | 10.01324 |
| 4 | 90 | not given | not given | 102.48 | 12.83 | 16.9 | 10.01384 |
| 5 | 170 | not given | 1.855 | 114.78 | 2.5 | 14.92 | 10.03034 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 484.44 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 147.75 | 14.45 | air |  |
| 3 | -284.94 | 5.49 | 1.43496 / 95.1 | element 2 |
| 4 | -174.1 | 0.15 | air |  |
| 5 | 143.58 | 15.68 | 1.49845 / 81.6 | element 3 |
| 6 | -272.35 | 0.15 | air |  |
| 7 | 107.99 | 7.87 | 1.69979 / 55.5 | element 4 |
| 8 | 225.28 | d8 | air |  |
| 9 | 46.5 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 21.8 | 5.52 | air |  |
| 11 | -206.83 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | 1041.43 | 4.27 | air | asphere |
| 13 | -26.41 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 23.95 | 6.33 | 1.85501 / 23.9 | element 8 |
| 15 | -115.31 | d15 | air |  |
| 16 | -46.57 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 47.89 | 6.6 | 1.81265 / 25.4 | element 10 |
| 18 | -889.82 | d18 | air |  |
| 19 | infinity | 1.8 | air | stop |
| 20 | -456.22 | 5.84 | 1.72794 / 38 | element 11 |
| 21 | -59.95 | 0.1 | air |  |
| 22 | 49.94 | 13.82 | 1.50014 / 65 | element 12 |
| 23 | -47.13 | 1.4 | 1.88814 / 40.8 | element 13 |
| 24 | -165.82 | 0.1 | air |  |
| 25 | 104.16 | 3.19 | 1.48915 / 70.2 | element 14 |
| 26 | 107.98 | 20.1 | air |  |
| 27 | 46.24 | 11.11 | 1.48915 / 70.2 | element 15 |
| 28 | -99.66 | 0.15 | air |  |
| 29 | -492.26 | 1.5 | 1.83932 / 37.2 | element 16 |
| 30 | 30.11 | 11.26 | 1.48915 / 70.2 | element 17 |
| 31 | -75.31 | 0.15 | air |  |
| 32 | 45.44 | 9.53 | 1.51314 / 60.5 | element 18 |
| 33 | -41.24 | 1.4 | 1.83932 / 37.2 | element 19 |
| 34 | 108.59 | 0.15 | air |  |
| 35 | 47.95 | 5.03 | 1.48915 / 70.2 | element 20 |
| 36 | 163.61 | 3.4 | air |  |
| 37 | infinity | 55.5 | 1.51825 / 64.2 | filter or cover plate |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 12 | 0 | 1.358E-10 | -5.379E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | Example 7 in text.md |
| f_4 | focal length | position 4 | 90 | mm | 0.36 | printed | Example 7 in text.md |
| f_5 | focal length | position 5 | 170 | mm | 0.68 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sister patent US5751497A prints the same lens as its numerical example 7.
- Misprint corrected: the thickness of the lens at surface 29 is 1.50, the patent text has 0.15.
  Examples of the same patent print 1.50 for this lens; with it the light from the axis meets in one
  point (blur 0.005 mm), with 0.15 it misses it by 0.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
