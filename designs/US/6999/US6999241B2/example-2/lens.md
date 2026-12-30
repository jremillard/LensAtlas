# Zoom lens, 13 elements, 4.687 to 55.776 mm, f/2.843 to 2.838

- lens: US6999241B2/example-2
- source: US6999241B2
- example: Example 2, 4 table 4 and the next two tables in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.687 to 55.776
- f_number: 2.843 to 2.838
- half_field_deg: 32.152 to 2.834
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, and video camera
and digital still camera using the zoom lens". It has 13 elements and 4 aspheric surfaces. The focal
length is 4.687 to 55.776 mm at f/2.843 to 2.838, with a half field of 32.152 to 2.834 degrees. The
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
| 1 | 4.687 | 2.843 | 32.152 | 0.7 | 27.5 | 7.5 | 2 | 2.660739 |
| 2 | 23.835 | 2.834 | 6.643 | 20.745 | 7.455 | 4.126 | 5.374 | 2.660828 |
| 3 | 55.776 | 2.838 | 2.834 | 26.5 | 1.7 | 7.469 | 2.301 | 2.413956 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.725 | 1.3 | 1.84666 / 23.9 | element 1 |
| 2 | 29.679 | 6 | 1.48749 / 70.4 | element 2 |
| 3 | -307.125 | 0.15 | air |  |
| 4 | 28.212 | 3.8 | 1.7725 / 49.6 | element 3 |
| 5 | 92.607 | d5 | air |  |
| 6 | 92.067 | 0.7 | 1.8061 / 33.3 | element 4 |
| 7 | 6.314 | 3.55 | air |  |
| 8 | -17.642 | 0.7 | 1.6968 / 55.6 | element 5 |
| 9 | -70 | 0.2 | air |  |
| 10 | 30.35 | 2.5 | 1.84666 / 23.9 | element 6 |
| 11 | -13.036 | 1 | 1.66547 / 55.2 | element 7 |
| 12 | 40 | d12 | air | asphere |
| 13 | infinity | 1.65 | air | stop |
| 14 | 9.504 | 2.5 | 1.60602 / 57.5 | element 8, asphere |
| 15 | -17.913 | 2.35 | air | asphere |
| 16 | 26.391 | 1.3 | 1.48749 / 70.4 | element 9 |
| 17 | -700 | 0.7 | 1.84666 / 23.9 | element 10 |
| 18 | 8.314 | d18 | air |  |
| 19 | 10.867 | 1.7 | 1.6968 / 55.6 | element 11 |
| 20 | 700 | 1 | 1.84666 / 23.9 | element 12 |
| 21 | 32.37 | 1.8 | 1.60602 / 57.5 | element 13 |
| 22 | -34.831 | d22 | air | asphere |
| 23 | infinity | 2.7 | 1.51633 / 64.1 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -1.34759E-04 | -1.15418E-06 | 1.95786E-08 | -1.44027E-09 |
| 14 | -0.392587 | -2.59655E-04 | 2.00442E-06 | -6.71309E-07 | 2.57405E-09 |
| 15 | -2.56247 | -8.58969E-05 | 9.52159E-08 | -5.51053E-07 | 0 |
| 22 | -134.562 | -1.82759E-04 | 1.30906E-05 | -2.63083E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.687 | mm | 0.0187 | printed | Example 2, 4 table 4 and the next two tables in text.md |
| f_2 | focal length | position 2 | 23.835 | mm | 0.0953 | printed | Example 2, 4 table 4 and the next two tables in text.md |
| f_3 | focal length | position 3 | 55.776 | mm | 0.223 | printed | Example 2, 4 table 4 and the next two tables in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d10 (surface 12) at the wide-angle end is printed as 26.500; 27.500 is used: with it d5
  + d10 is 28.200 at all three positions, and the focal length and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
