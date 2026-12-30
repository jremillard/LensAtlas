# Zoom lens, 10 elements, 5.096 to 58.771 mm, f/3.253 to 6.300

- lens: US8284496B2/lens-table-3
- source: US8284496B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.096 to 58.771
- f_number: 3.253 to 6.300
- half_field_deg: 37.73 to 3.833
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic pickup
apparatus using the same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.096 to
58.771 mm at f/3.253 to 6.300, with a half field of 37.73 to 3.833 degrees. The table gives 4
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
| 1 | 5.096 | 3.253 | 37.73 | 0.300 | 14.832 | 3.175 | 4.535 |
| 2 | 17.165 | 5.438 | 12.8 | 8.940 | 6.916 | 13.833 | 3.895 |
| 3 | 50.785 | 6.142 | 4.435 | 19.550 | 2.281 | 17.031 | 4.518 |
| 4 | 58.771 | 6.300 | 3.833 | 20.406 | 1.600 | 17.742 | 3.922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8017 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 16.6932 | 3.8 | 1.59201 / 67.02 | element 2 |
| 3 | -319.77 | d3 | air | asphere |
| 4 | 46.1252 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 6.4033 | 3.4783 | air |  |
| 6 | 311235.9057 | 0.7 | 1.7425 / 49.27 | element 4, asphere |
| 7 | 7.105 | 0.5292 | 1.63387 / 23.38 | element 5, asphere |
| 8 | 13.6297 | 0.3 | air | asphere |
| 9 | 11.934 | 1.79 | 1.92286 / 18.9 | element 6 |
| 10 | 22.89 | d10 | air |  |
| 11 | infinity | -0.1 | air | stop |
| 12 | 6.2026 | 3.32 | 1.59201 / 67.02 | element 7, asphere |
| 13 | -14.1286 | 0.14 | air | asphere |
| 14 | 7.1625 | 1.88 | 1.497 / 81.54 | element 8 |
| 15 | -10.2598 | 0.39 | 1.61293 / 37 | element 9 |
| 16 | 3.8991 | d16 | air |  |
| 17 | 63517.1399 | 2.72 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -11.1448 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.22246E-06 | -7.6508E-09 | -7.4937E-12 | 2.263E-13 | -1.4664E-15 |
| 6 | 0 | -1.65912E-03 | 2.92159E-05 | -1.86409E-07 | 1.1829E-08 | -2.1783E-10 |
| 7 | 0 | -2.62854E-03 | 3.59697E-05 | -3.84445E-08 | 0 | 0 |
| 8 | 0 | -1.55353E-03 | 3.59697E-05 | -3.84445E-08 | 0 | 0 |
| 12 | 0 | -4.28096E-04 | -1.14287E-05 | 1.26882E-06 | -1.3067E-07 | 4.8714E-09 |
| 13 | 0 | 4.52974E-04 | -1.0852E-05 | 2.133E-06 | -2.6027E-07 | 1.0872E-08 |
| 17 | 0 | 4.15743E-06 | -8.5746E-07 | 0 | 0 | 0 |
| 18 | 0 | -5.47643E-05 | -1.45284E-06 | 1.1E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.096 | mm | 0.0204 | printed | lens table of Lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.972 | mm | 0.0239 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 17.165 | mm | 0.0687 | printed | lens table of Lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.332 | mm | 0.0213 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 50.785 | mm | 0.203 | printed | lens table of Lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.956 | mm | 0.0238 | printed | lens table of Lens table 3 in text.md |
| f_4 | focal length | position 4 | 58.771 | mm | 0.235 | printed | lens table of Lens table 3 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.360 | mm | 0.0214 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1, 2 and 4 are the wide-angle, middle and telephoto positions of the patent, position 3
  is the one with ten times the shortest focal length.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
