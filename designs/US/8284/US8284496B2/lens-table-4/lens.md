# Zoom lens, 10 elements, 5.102 to 58.740 mm, f/3.252 to 6.300

- lens: US8284496B2/lens-table-4
- source: US8284496B2
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.102 to 58.740
- f_number: 3.252 to 6.300
- half_field_deg: 37.71 to 3.837
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic pickup
apparatus using the same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.102 to
58.740 mm at f/3.252 to 6.300, with a half field of 37.71 to 3.837 degrees. The table gives 4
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
| 1 | 5.102 | 3.252 | 37.71 | 0.300 | 13.010 | 3.165 | 4.545 |
| 2 | 17.151 | 5.432 | 12.81 | 9.226 | 6.255 | 13.812 | 3.916 |
| 3 | 50.824 | 6.167 | 4.436 | 19.557 | 2.204 | 17.146 | 4.480 |
| 4 | 58.740 | 6.300 | 3.837 | 20.410 | 1.597 | 17.728 | 3.937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4547 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 16.3748 | 3.8 | 1.59201 / 67.02 | element 2 |
| 3 | -303.0106 | d3 | air | asphere |
| 4 | 37.072 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 5.8165 | 3.3069 | air |  |
| 6 | 12019.2977 | 0.7 | 1.6935 / 53.21 | element 4, asphere |
| 7 | 6.1926 | 0.7 | 1.63387 / 23.38 | element 5, asphere |
| 8 | 12.9491 | 0.3 | air | asphere |
| 9 | 11.2636 | 1.79 | 1.92286 / 18.9 | element 6 |
| 10 | 18.5001 | d10 | air |  |
| 11 | infinity | -0.1 | air | stop |
| 12 | 6.1785 | 3.32 | 1.59201 / 67.02 | element 7, asphere |
| 13 | -11.1135 | 0.14 | air | asphere |
| 14 | 8.1838 | 1.88 | 1.497 / 81.54 | element 8 |
| 15 | -7.7822 | 0.39 | 1.61293 / 37 | element 9 |
| 16 | 4.099 | d16 | air |  |
| 17 | 63697.7428 | 2.72 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -11.1066 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.68825E-06 | -7.6508E-09 | -7.4937E-12 | 2.263E-13 | -1.4664E-15 |
| 6 | 0 | -1.95119E-03 | 2.58482E-05 | 7.62847E-08 | 1.1829E-08 | -2.1783E-10 |
| 7 | 0 | -3.26104E-03 | 3.69617E-05 | 2.40345E-07 | 0 | 0 |
| 8 | 0 | -1.88857E-03 | 3.69617E-05 | 2.40345E-07 | 0 | 0 |
| 12 | 0 | -6.14264E-04 | -1.17654E-05 | 1.26882E-06 | -1.3067E-07 | 4.8714E-09 |
| 13 | 0 | 4.27589E-04 | -1.0852E-05 | 2.133E-06 | -2.6027E-07 | 1.0872E-08 |
| 17 | 0 | 1.7071E-05 | -8.5746E-07 | 0 | 0 | 0 |
| 18 | 0 | -3.71076E-05 | -1.65799E-06 | 1.1E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.102 | mm | 0.0204 | printed | lens table of Lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.972 | mm | 0.0239 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 17.151 | mm | 0.0686 | printed | lens table of Lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.344 | mm | 0.0214 | printed | lens table of Lens table 4 in text.md |
| f_3 | focal length | position 3 | 50.824 | mm | 0.203 | printed | lens table of Lens table 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.908 | mm | 0.0236 | printed | lens table of Lens table 4 in text.md |
| f_4 | focal length | position 4 | 58.740 | mm | 0.235 | printed | lens table of Lens table 4 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.364 | mm | 0.0215 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1, 2 and 4 are the wide-angle, middle and telephoto positions of the patent, position 3
  is the one with ten times the shortest focal length.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
