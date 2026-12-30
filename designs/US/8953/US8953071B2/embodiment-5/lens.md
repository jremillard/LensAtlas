# Camera lens for a curved image sensor, 10.79 to 24.66 mm, f/2.86 to 5.45

- lens: US8953071B2/embodiment-5
- source: US8953071B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.79 to 24.66
- f_number: 2.86 to 5.45
- half_field_deg: 37.8 to 17.84
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony for an image sensor that is curved like a bowl, with a radius of 50 mm. The
curved image lets the lens do with few elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -50, not a plane.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 10.79 | 2.86 | 37.8 | 0.45 | 1.655 | 3.782 | 0.5 |
| 2 | 16.3 | 4.01 | 26.27 | 4.105 | 1.471 | 1.815 | 6.163 |
| 3 | 24.66 | 5.45 | 17.84 | 8.874 | 1.301 | 0.449 | 13.365 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.585 | 0.4 | 1.92286 / 20.880 | element 1 |
| 2 | 31.704 | 1.609 | 1.49700 / 81.608 | element 2 |
| 3 | -63.089 | d3 | air |  |
| 4 | -602.321 | 0.3 | 1.72903 / 54.041 | element 3, asphere |
| 5 | 6.155 | 1.509 | air | asphere |
| 6 | 81.6 | 1.4 | 1.48749 / 70.441 | element 4 |
| 7 | -5.827 | 0.3 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -64.103 | 1.5 | 1.49710 / 81.560 | element 5, asphere |
| 10 | -4.423 | d10 | air | asphere |
| 11 | -16.931 | 1.143 | 1.49700 / 81.608 | element 6 |
| 12 | -7.59 | 0.15 | air |  |
| 13 | -17.008 | 0.3 | 1.88100 / 40.139 | element 7 |
| 14 | 29.702 | 2.796 | air |  |
| 15 | -5.982 | 0.3 | 1.61881 / 63.855 | element 8, asphere |
| 16 | -12.5 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.51680 / 64.200 | filter |
| 18 | infinity | 1.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.4617E-03 | 1.45761E-05 | -1.82402E-08 | 0 |
| 5 | 0 | 1.13942E-03 | 9.18269E-05 | 3.19685E-06 | 0 |
| 9 | 0 | -1.12787E-04 | -2.90212E-05 | 2.67967E-06 | 0 |
| 10 | 0 | 9.14482E-04 | -1.66455E-05 | 4.06889E-06 | 0 |
| 15 | 0 | -6.24824E-04 | -2.83131E-05 | 3.01294E-06 | -1.41809E-07 |
| 16 | -0.619521 | -8.01398E-04 | 2.15819E-05 | -3.34605E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.79 | mm | 0.0432 | printed | table 14 |
| f_2 | focal length | position 2 | 16.3 | mm | 0.0652 | printed | table 14 |
| f_3 | focal length | position 3 | 24.66 | mm | 0.0986 | printed | table 14 |
| bf_1 | paraxial image distance from the last surface | position 1 | 1.7 | mm | 0.069 | printed | table 13 |
| bf_2 | paraxial image distance from the last surface | position 2 | 1.7 | mm | 0.0068 | printed | table 13 |
| bf_3 | paraxial image distance from the last surface | position 3 | 1.7 | mm | 0.056 | printed | table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of position 2 is printed as 6.30. It is read as 16.30, which follows from the
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.
