# Zoom lens, 21 elements, 29 to 294 mm, f/3.58 to 5.89

- lens: US5956184A/embodiment-1
- source: US5956184A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29 to 294
- f_number: 3.58 to 5.89
- half_field_deg: 38.16 to 4.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system having high zoom ratio". It has
21 elements and 1 aspheric surface. The focal length is 29 to 294 mm at f/3.58 to 5.89, with a half
field of 38.16 to 4.12 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d24 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.58 | 38.16 | 0.75222 | 32.62236 | 10.75991 | 16.02696 | 47.6992 |
| 2 | 50 | not given | not given | 20.3038 | 19.39953 | 11.86056 | 11.89951 | 71.91354 |
| 3 | 150 | not given | not given | 67.81332 | 7.81089 | 19.73793 | 3.66897 | 114.45346 |
| 4 | 294 | 5.89 | 4.12 | 92.91723 | 1.5925 | 25.37919 | 1.00898 | 119.86524 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.8843 | 2 | 1.79504 / 28.56 | element 1 |
| 2 | 91.2995 | 9.5 | 1.49782 / 82.52 | element 2 |
| 3 | -982.2627 | 0.1 | air |  |
| 4 | 92.0493 | 6 | 1.49782 / 82.52 | element 3 |
| 5 | 263.9914 | d5 | air |  |
| 6 | 101.9402 | 1.7 | 1.772789 / 49.45 | element 4, asphere |
| 7 | 19.68 | 8.5 | air |  |
| 8 | -53.5257 | 1.5 | 1.772789 / 49.45 | element 5 |
| 9 | 58.749 | 1.4884 | air |  |
| 10 | 40.2792 | 6 | 1.69911 / 27.83 | element 6 |
| 11 | -48.09 | 2 | air |  |
| 12 | -23.0675 | 1.4 | 1.840421 / 43.35 | element 7 |
| 13 | -160.8603 | 2.3 | 1.69911 / 27.83 | element 8 |
| 14 | -46.517 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 122.5654 | 4.5 | 1.5168 / 64.1 | element 9 |
| 17 | -46.8045 | 0.1 | air |  |
| 18 | 39.7988 | 5 | 1.5168 / 64.1 | element 10 |
| 19 | -139.5693 | 1.7 | 1.834 / 37.2 | element 11 |
| 20 | 111.2973 | d20 | air |  |
| 21 | -70.9038 | 3 | 1.648311 / 33.75 | element 12 |
| 22 | -45.0864 | 1.2 | air |  |
| 23 | -31.5132 | 1.6 | 1.603001 / 65.42 | element 13 |
| 24 | -145.9646 | d24 | air |  |
| 25 | -229.3568 | 1.8 | 1.834 / 37.2 | element 14 |
| 26 | 53.2216 | 8 | 1.48749 / 70.41 | element 15 |
| 27 | -45.3031 | 0.1 | air |  |
| 28 | 42.6916 | 9.7111 | 1.60311 / 60.64 | element 16 |
| 29 | -64.965 | 0.1 | air |  |
| 30 | 81.5036 | 7.5 | 1.48749 / 70.41 | element 17 |
| 31 | -44.4898 | 2 | 1.834 / 37.2 | element 18 |
| 32 | 115.7508 | 5.9348 | air |  |
| 33 | 347.2845 | 1.8 | 1.840421 / 43.35 | element 19 |
| 34 | 60.1686 | 1 | air |  |
| 35 | 84.985 | 11 | 1.648311 / 33.75 | element 20 |
| 36 | -22.4971 | 1.7 | 1.840421 / 43.35 | element 21 |
| 37 | -114.4714 | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 4.5923 | 4.2348E-06 | 2.3254E-06 | 2.0608E-07 | -4.5243E-09 | -7.0334E-11 | -3.6054E-12 | 3.6526E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 47.6992 | mm | 0.174 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 71.91354 | mm | 0.3 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 114.45346 | mm | 0.9 | printed | Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 294 | mm | 1.18 | printed | Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 119.86524 | mm | 1.764 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints F-number and field for the two ends only.
- The text prints C3 of surface 6 as 0.42348E15. It is read as 0.42348E-05, the size of this term in
  the other embodiments; with it the image is sharpest at the long focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
