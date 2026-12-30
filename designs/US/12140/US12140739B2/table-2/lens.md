# Zoom lens, 18 elements, 24.8 to 67.9 mm, f/2.92

- lens: US12140739B2/table-2
- source: US12140739B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 67.9
- f_number: 2.92
- half_field_deg: 42.57 to 16.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 18 elements and 4 aspheric surfaces. The focal
length is 24.8 to 67.9 mm at f/2.92, with a half field of 42.57 to 16.99 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d26 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 2.92 | 42.57 | 2 | 23.054 | 8.67 | 2.76 | 7.661 | 3.109 | 11.753954 |
| 2 | 50 | 2.92 | 22.57 | 21.966 | 7.122 | 3.016 | 2.196 | 8.136 | 10.012 | 22.935327 |
| 3 | 67.9 | 2.92 | 16.99 | 33.591 | 2 | 2 | 2.542 | 7.64 | 12.574 | 28.753434 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11836.018 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 263.606 | 3.519 | 1.816 / 46.59 | element 2 |
| 3 | 996.8722 | 0.2 | air |  |
| 4 | 97.5302 | 5.847 | 1.816 / 46.59 | element 3 |
| 5 | 894.1609 | d5 | air |  |
| 6 | 469.8262 | 2 | 1.58887 / 61.13 | element 4, asphere |
| 7 | 20.0932 | 8.459 | air |  |
| 8 | -202.0263 | 1.2 | 1.7725 / 49.62 | element 5 |
| 9 | 46.2591 | 0.2 | air |  |
| 10 | 32.7348 | 4.789 | 1.7552 / 27.57 | element 6 |
| 11 | 757.6545 | 3.868 | air |  |
| 12 | -30.1213 | 1.2 | 1.603 / 65.44 | element 7 |
| 13 | -58.1128 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 43.9945 | 3.971 | 1.90265 / 35.73 | element 8 |
| 16 | 1479.766 | 0.603 | air |  |
| 17 | 33.0299 | 7.156 | 1.49782 / 82.57 | element 9 |
| 18 | -34.0457 | 1.3 | 1.816 / 46.59 | element 10 |
| 19 | 92.8728 | d19 | air |  |
| 20 | 124.224 | 4.029 | 1.77387 / 47.25 | element 11, asphere |
| 21 | -37.2228 | 0.2 | air |  |
| 22 | -64.0093 | 1.2 | 1.85478 / 24.8 | element 12 |
| 23 | 21.9014 | 6.529 | 1.59319 / 67.9 | element 13 |
| 24 | -90.1349 | 0.921 | air |  |
| 25 | 48.318 | 5.294 | 1.834 / 37.18 | element 14 |
| 26 | -66.0132 | d26 | air |  |
| 27 | -1051.5067 | 3.25 | 1.94595 / 17.98 | element 15 |
| 28 | -55.5153 | 0.431 | air |  |
| 29 | -85.9904 | 1.2 | 1.6968 / 55.52 | element 16 |
| 30 | 23.6335 | d30 | air |  |
| 31 | -49.1357 | 1.3 | 1.9515 / 29.83 | element 17, asphere |
| 32 | -2454.5649 | d32 | air |  |
| 33 | 121.4403 | 4.78 | 1.88202 / 37.22 | element 18, asphere |
| 34 | -126.7893 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.12101E-06 | -1.77766E-09 | 2.07046E-12 | -3.82388E-16 |
| 20 | 0 | -1.59181E-05 | -3.41748E-10 | 5.2428E-11 | -1.12143E-13 |
| 31 | 0 | -8.64573E-06 | -1.8522E-08 | 3.17657E-11 | -2.40014E-13 |
| 33 | 0 | 1.15695E-06 | 7.529E-10 | -4.19329E-12 | 4.10233E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.75 | mm | 0.047 | printed | lens table of Table 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.57 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.94 | mm | 0.0918 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.76 | mm | 0.115 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
