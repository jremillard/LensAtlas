# Zoom lens, 8 elements, 24.7 to 43.6 mm, f/4.12 to 5.77

- lens: US5764421A/example-1
- source: US5764421A
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 43.6
- f_number: 4.12 to 5.77
- half_field_deg: 41.2 to 26.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having minimal aberration
fluctuation at short object distance". It has 8 elements and 3 aspheric surfaces. The focal length
is 24.7 to 43.6 mm at f/4.12 to 5.77, with a half field of 41.2 to 26.4 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.12 | 41.2 | 17.0576 | 8.5961 | 10.296 |
| 2 | 32.7 | 4.88 | 33.5 | 11.3276 | 4.1328 | 20.507 |
| 3 | 43.6 | 5.77 | 26.4 | 3.5774 | 1.5053 | 30.886 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.1416 | 1.8 | 1.6172 / 54.04 | element 1 |
| 2 | 18.8142 | 5.815 | air |  |
| 3 | 24.3471 | 3.1 | 1.84666 / 23.78 | element 2 |
| 4 | 35.6336 | d4 | air |  |
| 5 | 12.607 | 3.928 | 1.56873 / 63.16 | element 3, asphere |
| 6 | -538.1373 | 0.984 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | -12.8887 | 1.484 | 1.7555 / 25.07 | element 4 |
| 9 | -213.5174 | 1.051 | air |  |
| 10 | 59.5886 | 3.415 | 1.6779 / 55.33 | element 5 |
| 11 | -16.9057 | 0.5 | air | asphere |
| 12 | -35.2664 | 1.493 | 1.788 / 47.38 | element 6 |
| 13 | -28.7694 | d13 | air | asphere |
| 14 | -27.6818 | 2.6 | 1.84666 / 23.78 | element 7 |
| 15 | -17.622 | 3.378 | air |  |
| 16 | -15.8119 | 1.48 | 1.816 / 46.62 | element 8 |
| 17 | -305.6022 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.9123E-05 | 6.3965E-07 | 1.0293E-08 |
| 11 | 0 | 9.9357E-05 | 4.6137E-07 | 4.1321E-09 |
| 13 | 0 | 9.9122E-06 | 1.814E-07 | -9.656E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.296 | mm | 0.1482 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 32.7 | mm | 0.131 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 20.507 | mm | 0.1962 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 43.6 | mm | 0.174 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 30.886 | mm | 0.2616 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A6 of surface 5 is printed 0.63965 x 10^-4 and taken as 10^-6. With
  it the light meets within 0.04 mm over the whole picture at all positions, as printed it is spread
  over 8 mm.
- The spaces after surface 4 for a near object are 15.473, 9.353 and 0.745. The patent does not
  print the object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
