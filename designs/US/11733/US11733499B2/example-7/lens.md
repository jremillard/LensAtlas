# Camera lens, 17 elements, 34 mm, f/1.43

- lens: US11733499B2/example-7
- source: US11733499B2
- example: Example 7, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34
- f_number: 1.43
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 17 elements and four aspheric surfaces. The focal length
is 34 mm at f/1.43, with a half field of 33 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D7 | D11 | D17 | D21 | D33 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 34 | 8.039 | 1 | 1 | 3.313 | 1 |
| 2 | 175.05 | not given | 3.567 | 5.472 | 3.313 | 1 | 1.001 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 273.13198 | 1.8 | 1.49782 / 82.6 | element 1 |
| 2 | 26.63571 | 13.925 | air |  |
| 3 | -98.52314 | 1.8 | 1.48749 / 70.3 | element 2 |
| 4 | 58.60262 | 3.152 | 1.94594 / 18.0 | element 3 |
| 5 | 101.66252 | 3.142 | air |  |
| 6 | 53.75225 | 10.436 | 1.75500 / 52.3 | element 4 |
| 7 | -71.6126 | D7 | air |  |
| 8 | -45.10806 | 1.8 | 1.80301 / 25.5 | element 5 |
| 9 | -116.80856 | 0.2 | air | asphere |
| 10 | 47.22397 | 10.971 | 1.59201 / 67.0 | element 6 |
| 11 | -40.134 | D11 | air | asphere |
| 12 | -1586.6626 | 1.8 | 1.72825 / 28.4 | element 7 |
| 13 | 68.71244 | 3.086 | air |  |
| 14 | infinity | 3.025 | air | stop |
| 15 | -68.57829 | 1.8 | 1.73800 / 32.3 | element 8 |
| 16 | 20.10969 | 12 | 1.74310 / 49.4 | element 9 |
| 17 | -33.24316 | D17 | air | asphere |
| 18 | -59.11057 | 1.8 | 1.73800 / 32.3 | element 10 |
| 19 | 46.22177 | 0.241 | air |  |
| 20 | 45.59886 | 1.881 | 1.94594 / 18.0 | element 11 |
| 21 | 70.00265 | D21 | air |  |
| 22 | 47.37733 | 7.186 | 1.88202 / 37.2 | element 12, asphere |
| 23 | -49.42639 | 0.2 | air |  |
| 24 | -64.96238 | 3.324 | 1.49782 / 82.6 | element 13 |
| 25 | -40.2065 | 0.2 | air |  |
| 26 | 101.56843 | 1.8 | 1.88300 / 40.7 | element 14 |
| 27 | 209.60218 | 1.8 | 1.61266 / 44.5 | element 15 |
| 28 | 24.65699 | 7.101 | air |  |
| 29 | -50.06935 | 1.8 | 1.55298 / 55.1 | element 16 |
| 30 | 360.47016 | 1.8 | 1.95375 / 32.3 | element 17 |
| 31 | -492.6189 | 11 | air |  |
| 32 | infinity | 1.6 | 1.51680 / 64.1 | plate |
| 33 | infinity | D33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 3.85233E-06 | -3.31696E-10 | 1.06184E-13 | -6.34887E-15 |
| 11 | 0 | 3.77821E-06 | 2.86601E-09 | -2.15078E-12 | 4.16703E-15 |
| 17 | 0 | 1.14653E-05 | 3.35768E-10 | 2.01141E-11 | -1.03562E-15 |
| 22 | 0 | -5.47144E-06 | -7.00429E-09 | 1.65756E-11 | -1.71978E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.05 | printed | table 7 in text.md |
| m_2 | magnification | position 2 | -0.185 |  | 0.001 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant for a formula with kappa in place of 1 + K. Here K is the
  printed number minus 1.
- The glass of surface 10 is missing in the text. Index 1.5920 follows from the printed focal length
  of the second group (59.44 mm), from the focal length of the whole lens and from the place of the
  image, all three alike. It is the glass 1.59201 / 67.0 of the other examples.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 1.3 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
