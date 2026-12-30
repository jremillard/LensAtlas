# Camera lens, 7 elements, 35.78 to 107 mm, f/2.8 to 6.5

- lens: US5319405A/zoom-lens-36-to-107
- source: US5319405A
- example: zoom lens, f 35.78 to 107, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.78 to 107
- f_number: 2.8 to 6.5
- half_field_deg: 31.15 to 11.43
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 7 elements and 2
aspheric surfaces. The focal length is 35.78 to 107 mm at f/2.8 to 6.5, with a half field of 31.15
to 11.43 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 35.78 | 2.8 | 31.15 | 28.83 | 6.74 | 18.290767 |
| 2 | 55.91 | not given | not given | 12.29 | 5.53 | 29.778687 |
| 3 | 107 | 6.5 | 11.43 | 0.24 | 1.9 | 64.21645 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -105.5 | 1.97 | 1.72000 / 50.2 | element 1 |
| 2 | 32.25 | 0.56 | air |  |
| 3 | 22.77 | 3.11 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 39.83 | d4 | air |  |
| 5 | 41.72 | 3.2 | 1.57135 |  |
| 6 | -58.47 | 0.2 | air |  |
| 7 | 17.08 | 3.29 | 1.57135 / 53.0 | element 3 |
| 8 | 86.35 | 1.93 | air |  |
| 9 | -54.28 | 3.14 | 1.84666 / 23.9 | element 4 |
| 10 | 20.02 | 0.79 | air |  |
| 11 | 37.61 | 4.32 | 1.68893 / 31.1 | element 5 |
| 12 | -27.42 | 1.64 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -30 | 4.81 | 1.68893 / 31.1 | element 6 |
| 15 | -16.25 | 3.26 | air |  |
| 16 | -70.84 | 1.74 | 1.66672 / 48.3 | element 7, asphere |
| 17 | -71.15 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.978E-05 | -5.434E-06 | -6.943E-06 | 8.968E-08 | -2.661E-08 | -5.298E-10 | 4.975E-11 | 2.249E-12 | -2.905E-13 | 0 | 0 | 0 |
| 16 | 0 | -3.497E-02 | 2.158E-05 | -5.938E-05 | 7.697E-07 | -1.356E-08 | -2.059E-08 | -5.547E-10 | 1.551E-10 | 4.771E-12 | -3.289E-13 | 1.87E-15 | -8.291E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.78 | mm | 0.143 | printed | lens table of Zoom lens, f 35.78 to 107 in text.md |
| f_2 | focal length | position 2 | 55.91 | mm | 0.224 | printed | lens table of Zoom lens, f 35.78 to 107 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Zoom lens, f 35.78 to 107 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.31 | mm | 0.0732 | printed | lens table of zoom lens, f 35.78 to 107 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.81 | mm | 0.119 | printed | lens table of zoom lens, f 35.78 to 107 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.31 | mm | 0.257 | printed | lens table of zoom lens, f 35.78 to 107 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- A to E are the terms of r², r⁴ to r¹⁰, A' to D' those of r³ to r⁹, F to H those of r¹² to r¹⁶. The
  terms of r² count in the focal length: with them the table gives the printed focal lengths and
  back focal distances.
