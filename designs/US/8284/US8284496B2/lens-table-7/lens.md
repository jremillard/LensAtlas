# Zoom lens, 10 elements, 5.086 to 58.890 mm, f/3.206 to 6.300

- lens: US8284496B2/lens-table-7
- source: US8284496B2
- example: Lens table 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.086 to 58.890
- f_number: 3.206 to 6.300
- half_field_deg: 37.8 to 3.841
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic pickup
apparatus using the same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.086 to
58.890 mm at f/3.206 to 6.300, with a half field of 37.8 to 3.841 degrees. The table gives 4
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
| 1 | 5.086 | 3.206 | 37.8 | 0.300 | 15.568 | 3.145 | 4.506 |
| 2 | 17.107 | 5.505 | 12.89 | 8.174 | 7.186 | 14.373 | 3.900 |
| 3 | 50.691 | 6.226 | 4.452 | 19.085 | 2.437 | 17.296 | 4.609 |
| 4 | 58.890 | 6.300 | 3.841 | 19.938 | 1.780 | 18.074 | 3.866 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8397 | 0.9 | 1.94595 / 17.98 | element 1 |
| 2 | 16.4175 | 3.8 | 1.59201 / 67.02 | element 2 |
| 3 | -1225.7535 | d3 | air | asphere |
| 4 | 105.5527 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 6.4409 | 3.1624 | air |  |
| 6 | 5249.4851 | 0.7 | 1.76802 / 49.24 | element 4, asphere |
| 7 | 6.3406 | 0.85 | 1.72151 / 29.23 | element 5, asphere |
| 8 | 12.0206 | 0.3 | air | asphere |
| 9 | 9.8776 | 1.79 | 1.92286 / 18.9 | element 6 |
| 10 | 21.6457 | d10 | air |  |
| 11 | infinity | -0.1 | air | stop |
| 12 | 5.9463 | 3.32 | 1.59201 / 67.02 | element 7, asphere |
| 13 | -16.1041 | 0.14 | air | asphere |
| 14 | 6.7027 | 1.88 | 1.497 / 81.54 | element 8 |
| 15 | -8.0019 | 0.39 | 1.61293 / 37 | element 9 |
| 16 | 3.6794 | d16 | air |  |
| 17 | 116072.0079 | 2.72 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -11.0105 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.21105E-06 | -2.71619E-09 | -7.4937E-12 | 2.263E-13 | -1.4664E-15 |
| 6 | 0 | -5.04493E-04 | 1.29174E-05 | -2.29383E-07 | 1.1829E-08 | -2.1783E-10 |
| 7 | 0 | -2.07755E-03 | 1.23964E-05 | -4.35883E-08 | 0 | 0 |
| 8 | 0 | -4.31903E-04 | 1.23964E-05 | -4.35883E-08 | 0 | 0 |
| 12 | 0 | -4.1339E-04 | -1.55189E-05 | 1.26882E-06 | -1.3067E-07 | 4.8714E-09 |
| 13 | 0 | 3.77763E-04 | -1.0852E-05 | 2.133E-06 | -2.6027E-07 | 1.0872E-08 |
| 17 | 0 | -1.50949E-05 | -8.5746E-07 | 0 | 0 | 0 |
| 18 | 0 | -5.38393E-05 | -2.22443E-06 | 1.1E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.086 | mm | 0.0203 | printed | lens table of Lens table 7 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.924 | mm | 0.0237 | printed | lens table of Lens table 7 in text.md |
| f_2 | focal length | position 2 | 17.107 | mm | 0.0684 | printed | lens table of Lens table 7 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.318 | mm | 0.0213 | printed | lens table of Lens table 7 in text.md |
| f_3 | focal length | position 3 | 50.691 | mm | 0.203 | printed | lens table of Lens table 7 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.027 | mm | 0.0241 | printed | lens table of Lens table 7 in text.md |
| f_4 | focal length | position 4 | 58.890 | mm | 0.236 | printed | lens table of Lens table 7 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.284 | mm | 0.0211 | printed | lens table of Lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1, 2 and 4 are the wide-angle, middle and telephoto positions of the patent, position 3
  is the one with ten times the shortest focal length.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
