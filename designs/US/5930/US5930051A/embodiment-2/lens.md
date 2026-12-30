# Zoom lens, 19 elements, 29 to 77.6 mm, f/2.9

- lens: US5930051A/embodiment-2
- source: US5930051A
- example: Embodiment 2, TABLE 2 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.6
- f_number: 2.9
- half_field_deg: 37.85 to 15.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system for inner focusing". It has 19
elements and 2 aspheric surfaces. The focal length is 29 to 77.6 mm at f/2.9, with a half field of
37.85 to 15.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K; here K is the usual conic constant.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 2.9 | 37.85 | 0.8261 | 19.46506 | 12.07313 | 38.3352 |
| 2 | 50 | 2.9 | not given | 22.24225 | 7.31749 | 4.19484 | 60.11634 |
| 3 | 77.6 | 2.9 | 15.15 | 42.0706 | 1.45049 | 5.05013 | 76.15138 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 271.4309 | 2 | 1.834 / 37.35 | element 1 |
| 2 | 108.7819 | 10 | 1.49782 / 82.52 | element 2 |
| 3 | -260.4901 | 0.1 | air |  |
| 4 | 53.5997 | 7 | 1.49782 / 82.52 | element 3 |
| 5 | 99.9946 | d5 | air |  |
| 6 | 146.2345 | 1.7 | 1.840421 / 43.35 | element 4, asphere |
| 7 | 19.1783 | 6 | air |  |
| 8 | 97.7506 | 1.8 | 1.79631 / 40.9 | element 5 |
| 9 | 43.7419 | 4.5 | air |  |
| 10 | 66.9585 | 9 | 1.7552 / 27.61 | element 6 |
| 11 | -19.5475 | 1.7 | 1.772789 / 49.45 | element 7 |
| 12 | -76.6193 | 2.5 | air |  |
| 13 | -29.2863 | 1.7 | 1.840421 / 43.35 | element 8, asphere |
| 14 | -201.8791 | 2.5 | 1.5168 / 64.1 | element 9 |
| 15 | -64.3344 | d15 | air |  |
| 16 | infinity | 3 | air | stop |
| 17 | -207.9098 | 4.5 | 1.5168 / 64.1 | element 10 |
| 18 | -53.0815 | 0.1 | air |  |
| 19 | 143.8793 | 5 | 1.5168 / 64.1 | element 11 |
| 20 | -102.5909 | 0.1 | air |  |
| 21 | 82.8636 | 8.5 | 1.49782 / 82.52 | element 12 |
| 22 | -45.7961 | 2 | 1.804581 / 25.5 | element 13 |
| 23 | -181.8396 | d23 | air |  |
| 24 | 48.1959 | 7 | 1.61272 / 58.54 | element 14 |
| 25 | -410.9511 | 1.8 | 1.713 / 53.93 | element 15 |
| 26 | 66.2294 | 7 | air |  |
| 27 | infinity | 5.55 | air |  |
| 28 | 82.8754 | 2 | 1.796681 / 45.37 | element 16 |
| 29 | 46.0863 | 3 | air |  |
| 30 | 243.6005 | 7 | 1.61272 / 58.54 | element 17 |
| 31 | -60.642 | 0.1 | air |  |
| 32 | 56.8389 | 10 | 1.48749 / 70.41 | element 18 |
| 33 | -59.1395 | 2.65 | air |  |
| 34 | -43.8742 | 2 | 1.840421 / 43.35 | element 19 |
| 35 | -324.6336 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 24.1393 | 3.4165E-06 | -6.6394E-09 | 2.8336E-12 | -2.1355E-16 |
| 13 | -1.7942 | -3.334E-06 | 9.4927E-09 | -4.6413E-12 | 2.4339E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 2, TABLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.3352 | mm | 0.174 | printed | Embodiment 2, TABLE 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 2, TABLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 60.11634 | mm | 0.3 | printed | Embodiment 2, TABLE 2 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | Embodiment 2, TABLE 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 76.15138 | mm | 0.4656 | printed | Embodiment 2, TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 25 is printed as 0.713000. Used here: 1.713000, the glass with the printed
  Abbe number 53.93; it gives the printed focal lengths and image distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
