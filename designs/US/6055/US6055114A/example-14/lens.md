# Zoom lens, 15 elements, 28.8 to 194 mm, f/2.9

- lens: US6055114A/example-14
- source: US6055114A
- example: Example 14 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.9
- half_field_deg: 38.095 to 6.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 15 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.9, with a half field of 38.095 to
6.17 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.9 | 38.095 | 1.5 | 7.5535 | 44.941 | 21.9616 | 50.2372 |
| 2 | 70 | 2.9 | 16.65 | 27.0469 | 10.8417 | 18.4841 | 8.7679 | 76.9262 |
| 3 | 140 | 2.9 | 8.515 | 48.747 | 11.4417 | 7.5263 | 3.8265 | 89.3996 |
| 4 | 194 | 2.9 | 6.17 | 57.2784 | 12.0417 | 1.75 | 1.7958 | 91.2335 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.3062 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 79.2121 | 1 | air |  |
| 3 | 78.3091 | 11.2 | 1.60309 / 65.42 | element 2 |
| 4 | -532.8922 | 0.1 | air |  |
| 5 | 73.5167 | 4.3 | 1.6516 / 58.44 | element 3 |
| 6 | 126.0337 | d6 | air |  |
| 7 | 193.2957 | 1.2 | 1.7725 / 49.61 | element 4, asphere |
| 8 | 30.4799 | 7.95 | air |  |
| 9 | -225.6733 | 0.9 | 1.7725 / 49.61 | element 5 |
| 10 | 58.5416 | 3.9 | 1.84666 / 23.83 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -44.9319 | 1 | 1.6228 / 56.93 | element 7 |
| 13 | 52.8818 | 3.25 | 1.84666 / 23.83 | element 8 |
| 14 | 227.8615 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 88.1418 | 3.3 | 1.59319 / 67.87 | element 9 |
| 17 | -578.8843 | 0.1 | air |  |
| 18 | 49.4409 | 8.65 | 1.49782 / 82.52 | element 10 |
| 19 | -52.6791 | 1 | 1.835 / 42.97 | element 11 |
| 20 | 1988.2645 | d20 | air |  |
| 21 | 406.5779 | 4 | 1.6968 / 45.48 | element 12, asphere |
| 22 | -92.0325 | 0.1 | air |  |
| 23 | 67.905 | 13 | 1.6516 / 58.44 | element 13 |
| 24 | -50.351 | 0.1 | air |  |
| 25 | -76.7669 | 7 | 1.834 / 37.35 | element 14 |
| 26 | 43.6883 | 7 | air |  |
| 27 | 930.6501 | 4.65 | 1.62041 / 60.35 | element 15 |
| 28 | -56.3613 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.3794 | 3.85273E-07 | -1.17922E-09 | 2.51899E-12 | -1.71315E-15 |
| 21 | 10 | -4.22179E-06 | -7.52773E-10 | -5.36928E-13 | -2.80474E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 14 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 50.2372 | mm | 0.1728 | printed | Example 14 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Example 14 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 76.9262 | mm | 0.42 | printed | Example 14 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | Example 14 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 89.3996 | mm | 0.84 | printed | Example 14 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | Example 14 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 91.2335 | mm | 1.164 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: D5 at the long end is printed as 52.2784 and taken as 57.2784; then the focal
  length and the image distance follow.
- Under the table of aspheric terms the conic constants (kappa, 7.3794 and 11.0000) are labelled
  "r".
- The table was read by an AI from the text of the patent and traced before it was taken.
