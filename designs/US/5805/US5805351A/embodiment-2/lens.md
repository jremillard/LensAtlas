# Zoom lens, 14 elements, 24.5 to 48.5 mm, f/2.8

- lens: US5805351A/embodiment-2
- source: US5805351A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.5 to 48.5
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "High speed wide angle zoom lens system". It has 14
elements and 1 aspheric surface. The focal length is 24.5 to 48.5 mm at f/2.8, with a half field of
42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d6 | d11 | d17 | d26 | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 24.5 | 2.8 | 31.4924 | 1.224 | 13.3568 | 37.9905 | 42 |
| 2 | 34.5 | 2.8 | 14.205 | 9.3427 | 8.8167 | 41.1789 | not given |
| 3 | 48.5 | 2.8 | 1.9212 | 17.5804 | 3.6965 | 47.5341 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.0216 | 1.7 | 1.77279 / 49.44 | element 1 |
| 2 | 23.2585 | 11.003 | air | asphere |
| 3 | 496.4966 | 3 | 1.6968 / 55.61 | element 2 |
| 4 | 249.9164 | 0.1 | air |  |
| 5 | 41.3034 | 4.591 | 1.86074 / 23 | element 3 |
| 6 | 65.5133 | d6 | air |  |
| 7 | 71.2235 | 1.5 | 1.84666 / 23.82 | element 4 |
| 8 | 26.5288 | 7.545 | 1.5168 / 64.12 | element 5 |
| 9 | -195.8696 | 0.1 | air |  |
| 10 | 44.1757 | 5.492 | 1.77279 / 49.44 | element 6 |
| 11 | -237.0751 | d11 | air |  |
| 12 | infinity | 3 | air | stop |
| 13 | -40.1526 | 1.7 | 1.744 / 45.06 | element 7 |
| 14 | 131.1518 | 1 | air |  |
| 15 | 42.9285 | 4.98 | 1.80458 / 25.49 | element 8 |
| 16 | -70.9154 | 1.7 | 1.717 / 48.12 | element 9 |
| 17 | 41.7347 | d17 | air |  |
| 18 | -208.1704 | 5 | 1.744 / 45.06 | element 10 |
| 19 | -33.1322 | 0.1 | air |  |
| 20 | 101.9474 | 4.635 | 1.76684 / 46.76 | element 11 |
| 21 | -178.5845 | 2.341 | air |  |
| 22 | -56.7435 | 1.5 | 1.79504 / 28.61 | element 12 |
| 23 | -78.0953 | 0.1 | air |  |
| 24 | 104.7901 | 8.509 | 1.62041 / 60.29 | element 13 |
| 25 | -26.0195 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | 1232.879 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3627 | -3.676E-06 | -5.496E-09 | 3.604E-12 | -1.068E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | TABLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.9905 | mm | 0.147 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | TABLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.1789 | mm | 0.207 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.5341 | mm | 0.291 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the angle of view of the invention at the short end as 84 degrees. For the focal
  length of 24.5 mm that is the 24 x 36 mm film of single-lens reflex cameras.
- The table was read by an AI from the text of the patent and traced before it was taken.
