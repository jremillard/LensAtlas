# Camera lens, 17 elements, 34 mm, f/1.23

- lens: US11733499B2/example-5
- source: US11733499B2
- example: Example 5, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34
- f_number: 1.23
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 17 elements and four aspheric surfaces. The focal length
is 34 mm at f/1.23, with a half field of 32.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D8 | D12 | D20 | D22 | D32 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 34 | 11.884 | 1 | 1 | 6.166 | 1 |
| 2 | 150.03 | not given | 3.852 | 9.032 | 4.973 | 2.193 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.13006 | 3 | 1.48749 / 70.3 | element 1 |
| 2 | 28.19692 | 7.115 | air |  |
| 3 | 45 | 2.5 | 1.48749 / 70.3 | element 2 |
| 4 | 26.27934 | 4.321 | 1.94594 / 18.0 | element 3 |
| 5 | 30.02901 | 12.043 | air |  |
| 6 | -65.43865 | 1.8 | 1.67270 / 32.2 | element 4 |
| 7 | 58.22961 | 9.828 | 1.95375 / 32.3 | element 5 |
| 8 | -67.75158 | D8 | air |  |
| 9 | -41.64169 | 1.8 | 1.80301 / 25.5 | element 6 |
| 10 | -102.52647 | 1.333 | air | asphere |
| 11 | 123.1921 | 9.223 | 1.59349 / 67.0 | element 7 |
| 12 | -48.08539 | D12 | air |  |
| 13 | -59.34145 | 4.766 | 1.49782 / 82.6 | element 8 |
| 14 | -38.44313 | 1.5 | air |  |
| 15 | infinity | 4.305 | air | stop |
| 16 | -70.75074 | 1.8 | 1.73800 / 32.3 | element 9 |
| 17 | 32.10291 | 12 | 1.74310 / 49.4 | element 10 |
| 18 | -67.58277 | 0.2 | air | asphere |
| 19 | 54.4204 | 11.512 | 1.49782 / 82.6 | element 11 |
| 20 | -44.94038 | D20 | air |  |
| 21 | -89.95457 | 1.8 | 1.68893 / 31.2 | element 12 |
| 22 | 37.28507 | D22 | air | asphere |
| 23 | 48.04763 | 7.028 | 1.94594 / 18.0 | element 13 |
| 24 | -94.79098 | 0.2 | air |  |
| 25 | -1608.5541 | 6.876 | 1.84850 / 43.8 | element 14 |
| 26 | -33.12297 | 1.8 | 1.75520 / 27.6 | element 15 |
| 27 | 46.90755 | 4.956 | air |  |
| 28 | -1000 | 1.778 | 1.88202 / 37.2 | element 16, asphere |
| 29 | -69.56777 | 1.8 | 1.68893 / 31.2 | element 17 |
| 30 | 126.27453 | 12.098 | air |  |
| 31 | infinity | 1.6 | 1.51680 / 64.1 | plate |
| 32 | infinity | D32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.07931E-06 | 1.02113E-09 | 6.79561E-13 | 1.34649E-15 |
| 18 | 0 | 5.15405E-06 | 3.35051E-10 | 4.01187E-12 | 1.76325E-15 |
| 22 | -1 | -1.84764E-06 | 4.29577E-09 | -1.1842E-11 | 1.99488E-14 |
| 28 | 0 | -1.23474E-05 | -1.08882E-08 | -1.4645E-11 | -3.75662E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.05 | printed | table 5 in text.md |
| m_2 | magnification | position 2 | -0.1927 |  | 0.001 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant for a formula with kappa in place of 1 + K. Here K is the
  printed number minus 1.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 3.6 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
