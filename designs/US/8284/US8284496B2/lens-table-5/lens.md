# Zoom lens, 10 elements, 5.083 to 58.893 mm, f/3.245 to 6.300

- lens: US8284496B2/lens-table-5
- source: US8284496B2
- example: Lens table 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.083 to 58.893
- f_number: 3.245 to 6.300
- half_field_deg: 37.82 to 3.881
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic pickup
apparatus using the same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.083 to
58.893 mm at f/3.245 to 6.300, with a half field of 37.82 to 3.881 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.083 | 3.245 | 37.82 | 0.300 | 13.255 | 3.296 | 4.160 |
| 2 | 17.168 | 5.407 | 12.91 | 9.193 | 6.212 | 13.406 | 4.160 |
| 3 | 50.830 | 6.285 | 4.502 | 19.485 | 2.378 | 17.491 | 4.160 |
| 4 | 58.893 | 6.300 | 3.881 | 20.456 | 1.598 | 17.565 | 4.160 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9393 | 0.9 | 1.94595 / 17.98 | element 1 |
| 2 | 16.5045 | 3.8 | 1.59201 / 67.02 | element 2 |
| 3 | -1023.5356 | d3 | air | asphere |
| 4 | 57.8193 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 6.0512 | 3.0813 | air |  |
| 6 | 13937.0727 | 0.7 | 1.6935 / 53.21 | element 4, asphere |
| 7 | 6.0041 | 0.85 | 1.63387 / 23.38 | element 5, asphere |
| 8 | 12.3693 | 0.3 | air | asphere |
| 9 | 10.9029 | 1.79 | 1.92286 / 18.9 | element 6 |
| 10 | 19.3733 | d10 | air |  |
| 11 | infinity | -0.1 | air | stop |
| 12 | 5.9431 | 3.32 | 1.59201 / 67.02 | element 7, asphere |
| 13 | -14.3881 | 0.14 | air | asphere |
| 14 | 6.3074 | 1.88 | 1.497 / 81.54 | element 8 |
| 15 | -8.0245 | 0.39 | 1.61293 / 37 | element 9 |
| 16 | 3.6314 | d16 | air |  |
| 17 | 34988.2749 | 2.72 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -10.5779 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.35195E-06 | -2.29098E-09 | -7.4937E-12 | 2.263E-13 | -1.4664E-15 |
| 6 | 0 | -1.37173E-03 | 3.18973E-05 | -4.05423E-07 | 1.1829E-08 | -2.1783E-10 |
| 7 | 0 | -2.83242E-03 | 3.8361E-05 | -3.39659E-07 | 0 | 0 |
| 8 | 0 | -1.3321E-03 | 3.8361E-05 | -3.39659E-07 | 0 | 0 |
| 12 | 0 | -4.24607E-04 | -1.37556E-05 | 1.26882E-06 | -1.3067E-07 | 4.8714E-09 |
| 13 | 0 | 4.80281E-04 | -1.0852E-05 | 2.133E-06 | -2.6027E-07 | 1.0872E-08 |
| 17 | 0 | 1.15108E-04 | -8.5746E-07 | 0 | 0 | 0 |
| 18 | 0 | 6.41007E-05 | -2.25212E-06 | 1.1E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.083 | mm | 0.0203 | printed | lens table of Lens table 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.593 | mm | 0.0224 | printed | lens table of Lens table 5 in text.md |
| f_2 | focal length | position 2 | 17.168 | mm | 0.0687 | printed | lens table of Lens table 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.597 | mm | 0.0224 | printed | lens table of Lens table 5 in text.md |
| f_3 | focal length | position 3 | 50.830 | mm | 0.203 | printed | lens table of Lens table 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.597 | mm | 0.0224 | printed | lens table of Lens table 5 in text.md |
| f_4 | focal length | position 4 | 58.893 | mm | 0.236 | printed | lens table of Lens table 5 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.601 | mm | 0.0224 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1, 2 and 4 are the wide-angle, middle and telephoto positions of the patent, position 3
  is the one with ten times the shortest focal length.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
