# Projection lens, 14 elements, 9.7 mm, f/2

- lens: US7965449B2/example-3
- source: US7965449B2
- example: Table 3 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.7
- f_number: 2
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 9.7 mm at f/2, with a half field of
50.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.7 | infinity | 2 | 50.7 | 19.47 | 19.82 | 0.01228813 |
| 2 | 9.7 | 1200 | 2 | 50.7 | 17.91 | 21.38 | 0.007373149 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.429 | 7 | 1.491 / 57.6 | element 1, asphere |
| 2 | -423.409 | 10 | air | asphere |
| 3 | 36.171 | 2.2 | 1.5168 / 64.2 | element 2 |
| 4 | 23.118 | 7.37 | air |  |
| 5 | 137 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 17.446 | d6 | air |  |
| 7 | -24.089 | 1.5 | 1.64 / 60.2 | element 4 |
| 8 | 43.321 | 5 | 1.64769 / 33.8 | element 5 |
| 9 | -31.838 | d9 | air |  |
| 10 | 44.18 | 3.09 | 1.84666 / 23.8 | element 6 |
| 11 | -425.885 | -1 | air |  |
| 12 | infinity | 9.5 | air | stop |
| 13 | 26.663 | 1.2 | 1.83481 / 42.7 | element 7 |
| 14 | 17.241 | 8.4 | 1.48749 / 70.4 | element 8 |
| 15 | -29.865 | 0.1 | air |  |
| 16 | -28.571 | 1.5 | 1.83481 / 42.7 | element 9 |
| 17 | 24.719 | 7.95 | 1.5168 / 64.2 | element 10 |
| 18 | -30.757 | 1.95 | air |  |
| 19 | 957.189 | 3.2 | 1.51007 / 56.2 | element 11, asphere |
| 20 | -200 | 2.22 | air | asphere |
| 21 | -162.015 | 1.5 | 1.84666 / 23.8 | element 12 |
| 22 | 31.818 | 7.24 | 1.497 / 81.6 | element 13 |
| 23 | -56.569 | 0.4 | air |  |
| 24 | 52.067 | 8.79 | 1.497 / 81.6 | element 14 |
| 25 | -33.722 | 12.2 | air |  |
| 26 | infinity | 26.3 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2 | 1.6536706E-04 | 1.9462419E-05 | -6.1389797E-07 | 3.2220995E-09 | 1.1448297E-10 | -3.378406E-13 | -1.8923987E-14 | -1.5559815E-16 | -3.8305295E-19 | 7.4877258E-20 | 0 | 0 | 0 | 0 |
| 2 | -4.7978309 | 2.0873914E-04 | 9.7600268E-06 | -1.1003638E-07 | -4.789774E-09 | -6.0840984E-11 | 4.5406167E-13 | 3.890026E-14 | 6.1910785E-16 | 8.1640641E-18 | -4.7479653E-19 | 0 | 0 | 0 | 0 |
| 19 | -1 | 0 | 2.2954828E-05 | -4.4613019E-06 | 1.3453631E-07 | 4.2498147E-08 | -3.0598722E-09 | -3.1216044E-11 | 5.9253708E-12 | -7.2672451E-15 | 5.2045367E-16 | 1.1521679E-16 | 1.1998512E-17 | 2.8205726E-19 | -1.3669204E-19 |
| 20 | -1 | 0 | 3.3004816E-05 | -4.602621E-06 | 2.9236019E-07 | 4.5018007E-09 | 7.6313118E-10 | -2.262982E-10 | 1.0191875E-11 | 4.5810261E-15 | 6.7639368E-16 | 2.9016377E-17 | -3.8795886E-18 | 3.9118847E-19 | -8.2761988E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.0388 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 9.7 | mm | 0.0388 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two focus settings: an object at infinity and at 1.2 m. The spaces d6 and d9 change.
- The table was read by an AI from the text of the patent and traced before it was taken.
