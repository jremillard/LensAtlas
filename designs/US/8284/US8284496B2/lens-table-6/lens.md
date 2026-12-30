# Zoom lens, 10 elements, 5.086 to 58.787 mm, f/3.258 to 6.300

- lens: US8284496B2/lens-table-6
- source: US8284496B2
- example: Lens table 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.086 to 58.787
- f_number: 3.258 to 6.300
- half_field_deg: 37.79 to 3.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic pickup
apparatus using the same". It has 10 elements and 9 aspheric surfaces. The focal length is 5.086 to
58.787 mm at f/3.258 to 6.300, with a half field of 37.79 to 3.83 degrees. The table gives 4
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
| 1 | 5.086 | 3.258 | 37.79 | 0.300 | 13.237 | 3.160 | 4.550 |
| 2 | 17.164 | 5.440 | 12.77 | 9.415 | 6.404 | 13.833 | 3.895 |
| 3 | 50.691 | 6.226 | 4.439 | 19.652 | 2.361 | 17.433 | 4.061 |
| 4 | 58.787 | 6.300 | 3.83 | 20.551 | 1.597 | 17.752 | 3.912 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8145 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 16.5877 | 3.8 | 1.59201 / 67.02 | element 2 |
| 3 | -225.6054 | d3 | air | asphere |
| 4 | 69.9769 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 6.0251 | 3.0241 | air |  |
| 6 | 863.6638 | 0.7 | 1.7425 / 49.27 | element 4, asphere |
| 7 | 6.6265 | 0.8451 | 1.63387 / 23.38 | element 5, asphere |
| 8 | 15.2235 | 0.3 | air | asphere |
| 9 | 11.6966 | 1.79 | 1.92286 / 18.9 | element 6 |
| 10 | 21.5616 | d10 | air |  |
| 11 | infinity | -0.1 | air | stop |
| 12 | 6.0023 | 3.32 | 1.59201 / 67.02 | element 7, asphere |
| 13 | -13.8703 | 0.14 | air | asphere |
| 14 | 7.1798 | 1.88 | 1.497 / 81.54 | element 8 |
| 15 | -8.1988 | 0.39 | 1.61293 / 37 | element 9 |
| 16 | 3.9435 | d16 | air | asphere |
| 17 | 104006.0363 | 2.72 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -10.9002 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.62567E-06 | -7.6508E-09 | -7.4937E-12 | 2.263E-13 | -1.4664E-15 |
| 6 | 0 | -1.23855E-03 | 1.19059E-05 | 1.01518E-07 | 1.1829E-08 | -2.1783E-10 |
| 7 | 0 | -2.20526E-03 | 1.4614E-05 | 3.55363E-07 | 0 | 0 |
| 8 | 0 | -1.17262E-03 | 1.4614E-05 | 3.55363E-07 | 0 | 0 |
| 12 | 0 | -5.17903E-04 | -2.08079E-05 | 1.26882E-06 | -1.3067E-07 | 4.8714E-09 |
| 13 | 0 | 1.94464E-04 | -1.0852E-05 | 2.133E-06 | -2.6027E-07 | 1.0872E-08 |
| 16 | 0 | 5.34119E-04 | 2.65221E-05 | 5.33697E-07 | 0 | 0 |
| 17 | 0 | -2.41581E-06 | -8.5746E-07 | 0 | 0 | 0 |
| 18 | 0 | -5.48318E-05 | -1.48866E-06 | 1.1E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.086 | mm | 0.0203 | printed | lens table of Lens table 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.988 | mm | 0.024 | printed | lens table of Lens table 6 in text.md |
| f_2 | focal length | position 2 | 17.164 | mm | 0.0687 | printed | lens table of Lens table 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.332 | mm | 0.0213 | printed | lens table of Lens table 6 in text.md |
| f_3 | focal length | position 3 | 50.691 | mm | 0.203 | printed | lens table of Lens table 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.499 | mm | 0.022 | printed | lens table of Lens table 6 in text.md |
| f_4 | focal length | position 4 | 58.787 | mm | 0.235 | printed | lens table of Lens table 6 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.350 | mm | 0.0214 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1, 2 and 4 are the wide-angle, middle and telephoto positions of the patent, position 3
  is the one with ten times the shortest focal length.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
