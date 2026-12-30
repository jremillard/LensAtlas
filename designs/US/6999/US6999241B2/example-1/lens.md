# Zoom lens, 13 elements, 4.658 to 55.3 mm, f/2.84 to 2.832

- lens: US6999241B2/example-1
- source: US6999241B2
- example: Example 1, 1 table 1 and the next two tables in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.658 to 55.3
- f_number: 2.84 to 2.832
- half_field_deg: 32.359 to 2.863
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, and video camera
and digital still camera using the zoom lens". It has 13 elements and 4 aspheric surfaces. The focal
length is 4.658 to 55.3 mm at f/2.84 to 2.832, with a half field of 32.359 to 2.863 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.658 | 2.84 | 32.359 | 0.7 | 27.5 | 7.5 | 2 | 2.614547 |
| 2 | 23.539 | 2.826 | 6.737 | 20.736 | 7.464 | 4.155 | 5.345 | 2.614233 |
| 3 | 55.3 | 2.832 | 2.863 | 26.5 | 1.7 | 7.44 | 2.06 | 2.614768 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.574 | 1.3 | 1.84666 / 23.9 | element 1 |
| 2 | 29.062 | 6 | 1.48749 / 70.4 | element 2 |
| 3 | -428.263 | 0.15 | air |  |
| 4 | 28.204 | 3.8 | 1.7725 / 49.6 | element 3 |
| 5 | 93.817 | d5 | air |  |
| 6 | 93.817 | 0.7 | 1.8061 / 33.3 | element 4 |
| 7 | 6.295 | 3.55 | air |  |
| 8 | -20.692 | 0.7 | 1.6968 / 55.6 | element 5 |
| 9 | 100 | 0.2 | air |  |
| 10 | 27.934 | 2.5 | 1.84666 / 23.9 | element 6 |
| 11 | -13.282 | 1 | 1.66547 / 55.2 | element 7 |
| 12 | 79.253 | d12 | air | asphere |
| 13 | infinity | 1.65 | air | stop |
| 14 | 9.655 | 2.5 | 1.60602 / 57.5 | element 8, asphere |
| 15 | -19.001 | 2.35 | air | asphere |
| 16 | 19.879 | 1.3 | 1.48749 / 70.4 | element 9 |
| 17 | -700 | 0.7 | 1.84666 / 23.9 | element 10 |
| 18 | 8.208 | d18 | air |  |
| 19 | 11.189 | 1.7 | 1.6968 / 55.6 | element 11 |
| 20 | 700 | 1 | 1.80518 / 25.4 | element 12 |
| 21 | 36.974 | 1.8 | 1.60602 / 57.5 | element 13 |
| 22 | -38.063 | d22 | air | asphere |
| 23 | infinity | 2.7 | 1.51633 / 64.1 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -1.23365E-04 | -1.24521E-06 | 3.0633E-08 | -1.68776E-09 |
| 14 | -0.345053 | -2.55575E-04 | 2.2932E-06 | -6.14819E-07 | 4.25557E-09 |
| 15 | -2.50386 | -8.71189E-05 | 5.71117E-07 | -4.7271E-07 | 0 |
| 22 | -183.155 | -2.1634E-04 | 1.48111E-05 | -3.17582E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.658 | mm | 0.0186 | printed | Example 1, 1 table 1 and the next two tables in text.md |
| f_2 | focal length | position 2 | 23.539 | mm | 0.0942 | printed | Example 1, 1 table 1 and the next two tables in text.md |
| f_3 | focal length | position 3 | 55.3 | mm | 0.221 | printed | Example 1, 1 table 1 and the next two tables in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d10 (surface 12) at the wide-angle end is printed as 26.500; 27.500 is used: with it d5
  + d10 is 28.200 at all three positions, and the focal length and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
