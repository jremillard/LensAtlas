# Zoom lens, 8 elements, 6.7 to 32.16 mm, f/3.578 to 4.245

- lens: US8896931B2/embodiment-3
- source: US8896931B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 32.16
- f_number: 3.578 to 4.245
- half_field_deg: 31.241 to 6.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 8
elements and 15 aspheric surfaces. The focal length is 6.7 to 32.16 mm at f/3.578 to 4.245, with a
half field of 31.24 to 6.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 3.578 | 31.241 | 0.868 | 16.62 | 5.45 | 8.398 |
| 2 | 14.679 | 3.988 | 14.085 | 9.651 | 7.84 | 3.153 | 10.695 |
| 3 | 32.16 | 4.245 | 6.56 | 16.706 | 0.78 | 1.482 | 12.365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.539 | 0.8 | 1.6349 / 23.8684 | element 1, asphere |
| 2 | 30.579 | 0.1 | air | asphere |
| 3 | 22.783 | 1.4 | 1.5311 / 55.9073 | element 2, asphere |
| 4 | 46.348 | 0.15 | air | asphere |
| 5 | 34.882 | 3.979 | 1.5311 / 55.9073 | element 3, asphere |
| 6 | -27.706 | d6 | air | asphere |
| 7 | -12.149 | 0.7 | 1.5311 / 55.9073 | element 4, asphere |
| 8 | 5.451 | 2.581 | air | asphere |
| 9 | 9.066 | 1.558 | 1.6349 / 23.8684 | element 5, asphere |
| 10 | 15.168 | d10 | air | asphere |
| 11 | 6.933 | 0.934 | 1.5311 / 55.9073 | element 6, asphere |
| 12 | 10.064 | 1 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 7.193 | 3.3 | 1.4971 / 81.5584 | element 7, asphere |
| 15 | -11.908 | 0.902 | air | asphere |
| 16 | 11.799 | 0.55 | 1.6349 / 23.8684 | element 8, asphere |
| 17 | 5.623 | d17 | air |  |
| 18 | infinity | 0.38 | 1.5523 / 63.4232 |  |
| 19 | infinity | 1.84 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.1973 |  |
| 21 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.686E-05 | 2.632E-07 | -2.265E-09 | 0 |
| 2 | 0 | -1.707E-05 | 1.526E-07 | -2.138E-09 | 0 |
| 3 | 0 | -1.802E-05 | -6.94E-07 | -2.95E-10 | 0 |
| 4 | 0 | 1.803E-05 | -7.876E-07 | 1.311E-09 | 0 |
| 5 | 0 | 4.343E-05 | -3.532E-07 | 2.255E-10 | 0 |
| 6 | 0 | 3.446E-05 | -3.186E-07 | 0 | 0 |
| 7 | 0 | 5.158E-04 | -1.702E-06 | 0 | 0 |
| 8 | 0 | -6.024E-04 | 3.534E-05 | -1.285E-06 | 2.57E-08 |
| 9 | 0 | -1.694E-05 | 3.739E-05 | -8.957E-07 | 0 |
| 10 | 0 | 9.751E-05 | 3.181E-05 | -1.243E-06 | 0 |
| 11 | 0 | 3.371E-04 | 2.528E-05 | 7.64E-07 | -9.118E-08 |
| 12 | 0 | 6.439E-04 | 4.387E-05 | 0 | 0 |
| 14 | 0 | -7.671E-04 | -2.306E-05 | -1.518E-06 | 1.05E-07 |
| 15 | 0 | -1.218E-03 | 2.279E-05 | 0 | 0 |
| 16 | 0 | -1.3E-03 | 2.176E-05 | 1.327E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.0268 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 14.679 | mm | 0.0587 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 32.16 | mm | 0.129 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
