# Zoom lens, 12 elements, 1 to 16.18 mm, f/1.65 to 2.47

- lens: US6084722A/example-1
- source: US6084722A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.18
- f_number: 1.65 to 2.47
- half_field_deg: 27.95 to 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type and image pickup
apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 16.18 mm at f/1.65
to 2.47, with a half field of 27.95 to 1.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.17 | 8.24 | 4.45 | 0.71 | 0.2629082 |
| 2 | 7.52 | not given | not given | 6.84 | 1.56 | 3.58 | 1.58 | 0.2661123 |
| 3 | 16.18 | 2.47 | 1.9 | 8.11 | 0.29 | 4.5 | 0.66 | 0.2655288 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.267 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 7.836 | 0.99 | 1.603112 / 60.7 | element 2 |
| 3 | -531.339 | 0.04 | air |  |
| 4 | 7.642 | 0.6 | 1.696797 / 55.5 | element 3 |
| 5 | 20.339 | d5 | air |  |
| 6 | 10.272 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.653 | 0.51 | air |  |
| 8 | 35.74 | 0.16 | 1.696797 / 55.5 | element 5 |
| 9 | 6.961 | 0.3 | air |  |
| 10 | -3.392 | 0.16 | 1.696797 / 55.5 | element 6 |
| 11 | 32.469 | 0.09 | air |  |
| 12 | 5.32 | 0.41 | 1.84666 / 23.8 | element 7 |
| 13 | -9.741 | d13 | air |  |
| 14 | infinity | 0.64 | air | stop |
| 15 | -4.155 | 0.18 | 1.622992 / 58.1 | element 8 |
| 16 | 11.372 | 0.18 | air |  |
| 17 | 6.638 | 0.85 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -3.736 | d18 | air |  |
| 19 | 7.166 | 0.51 | 1.583126 / 59.4 | element 10, asphere |
| 20 | -23.566 | 0.03 | air |  |
| 21 | 5.042 | 0.18 | 1.84666 / 23.8 | element 11 |
| 22 | 2.805 | 0.96 | 1.48749 / 70.2 | element 12 |
| 23 | -9.802 | d23 | air |  |
| 24 | infinity | 0.35 | 1.51633 / 64.2 | plate |
| 25 | infinity | 0.71 | air |  |
| 26 | infinity | 0.24 | 1.55 / 60 | plate |
| 27 | infinity | 3.54 | 1.58913 / 61.2 | plate |
| 28 | infinity | 0.43 | 1.52 / 64 | plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.321676 | -5.02199E-03 | 3.43423E-04 | -5.34423E-05 | 6.63471E-06 |
| 19 | 8.20606 | -3.23828E-03 | -3.13477E-04 | 1.5891E-05 | -1.56447E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 7.52 | mm | 0.0301 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 16.18 | mm | 0.0647 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- Misprint corrected: the thickness of surface 10 is printed as 8.16 and taken as 0.16, as in
  example 2. Then the three printed focal lengths follow; with 8.16 the shortest is 3.62.
- The table was read by an AI from the text of the patent and traced before it was taken.
