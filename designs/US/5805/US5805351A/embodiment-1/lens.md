# Zoom lens, 14 elements, 24.5 to 48.5 mm, f/2.8

- lens: US5805351A/embodiment-1
- source: US5805351A
- example: TABLE 1 in text.md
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
| 1 | 24.5 | 2.8 | 27.6927 | 1 | 14.3618 | 37.9994 | 42 |
| 2 | 34.5 | 2.8 | 12.0623 | 8.2989 | 8.6361 | 41.5185 | not given |
| 3 | 48.5 | 2.8 | 1 | 15.7039 | 2.8473 | 48.1486 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 251.7097 | 1.7 | 1.7481 / 52.28 | element 1 |
| 2 | 25.3387 | 7.3 | air |  |
| 3 | 59.1496 | 3 | 1.6968 / 55.61 | element 2, asphere |
| 4 | 38.5055 | 4.597 | air |  |
| 5 | 62.688 | 4.538 | 1.86074 / 23 | element 3 |
| 6 | 181.1265 | d6 | air |  |
| 7 | 65.0169 | 1.7 | 1.84666 / 23.82 | element 4 |
| 8 | 25.7899 | 8.325 | 1.5168 / 64.12 | element 5 |
| 9 | -126.0725 | 0.1 | air |  |
| 10 | 34.2492 | 5.599 | 1.72 / 50.28 | element 6 |
| 11 | 551.9646 | d11 | air |  |
| 12 | infinity | 2.5 | air | stop |
| 13 | -43.604 | 1.7 | 1.744 / 45.06 | element 7 |
| 14 | 537.99 | 2.392 | air |  |
| 15 | -1000 | 4.915 | 1.80458 / 25.49 | element 8 |
| 16 | -25.8752 | 1.7 | 1.717 / 48.12 | element 9 |
| 17 | 115.0743 | d17 | air |  |
| 18 | 4680.4013 | 5.643 | 1.7335 / 51.11 | element 10 |
| 19 | -36.0083 | 0.1 | air |  |
| 20 | 68.3184 | 5.719 | 1.6516 / 58.54 | element 11 |
| 21 | -73.455 | 2.813 | air |  |
| 22 | -39.8504 | 1.7 | 1.79504 / 28.61 | element 12 |
| 23 | -79.4825 | 0.1 | air |  |
| 24 | -548.0632 | 6.505 | 1.62041 / 60.29 | element 13 |
| 25 | -29.7507 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | -418.2519 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.678E-06 | 8.151E-09 | -9.374E-12 | 2.668E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.9994 | mm | 0.147 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.5185 | mm | 0.207 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.1486 | mm | 0.291 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the angle of view of the invention at the short end as 84 degrees. For the focal
  length of 24.5 mm that is the 24 x 36 mm film of single-lens reflex cameras.
- The table was read by an AI from the text of the patent and traced before it was taken.
