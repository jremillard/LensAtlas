# Camera lens, 14 elements, 41.65 mm, f/1.24

- lens: US9291878B2/embodiment-3
- source: US9291878B2
- example: Embodiment 3, TABLE-US-00015 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.65
- f_number: 1.24
- half_field_deg: 14.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus and camera system". It has 14 elements and 2
aspheric surfaces. The focal length is 41.65 mm at f/1.24, with a half field of 14.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.7082 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.9668 | 4.7625 | 2.001 / 29.1 | element 1 |
| 2 | -290.7305 | 0.2 | air |  |
| 3 | 32.2785 | 4.0478 | 1.883 / 40.8 | element 2 |
| 4 | 41.467 | 2.7005 | air |  |
| 5 | 894.6902 | 1 | 1.6727 / 32.2 | element 3 |
| 6 | 24.8858 | 6.3655 | air |  |
| 7 | infinity | 4.8735 | air | stop |
| 8 | -24.3216 | 1 | 1.76182 / 26.6 | element 4 |
| 9 | 239.0976 | 6.5092 | 1.7725 / 49.6 | element 5 |
| 10 | -26.8385 | 1.3534 | air |  |
| 11 | -22.9479 | 1 | 1.7552 / 27.5 | element 6 |
| 12 | -62.9382 | 4.5963 | 2.001 / 29.1 | element 7 |
| 13 | -29.8302 | 0.3 | air |  |
| 14 | 40.7956 | 5.3255 | 1.7725 / 49.5 | element 8, asphere |
| 15 | -446.8495 | 1.7998 | air |  |
| 16 | 143.5616 | 1 | 1.7495 / 35 | element 9 |
| 17 | 27.3081 | 7.7138 | air |  |
| 18 | 28.1145 | 2.3541 | 1.7725 / 49.6 | element 10 |
| 19 | 35.5098 | 3.1143 | air |  |
| 20 | 29.6193 | 3.9836 | 1.62262 / 58.2 | element 11, asphere |
| 21 | 495.2475 | 0.8 | air |  |
| 22 | 42.4051 | 1.3337 | 1.61293 / 37 | element 12 |
| 23 | 20.5442 | 3.5857 | air |  |
| 24 | 53.3904 | 4.9531 | 1.91082 / 35.2 | element 13 |
| 25 | -37.7765 | 1.0084 | 1.68893 / 31.2 | element 14 |
| 26 | 109.7238 | 15.1191 | air |  |
| 27 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -9.65376E-07 | 6.71575E-09 | -1.3364E-10 | 1.24173E-12 | -6.02517E-15 | 1.46685E-17 | -1.41585E-20 |
| 20 | 0 | -2.62182E-06 | 1.20313E-09 | -1.20966E-10 | 1.83438E-12 | -1.45822E-14 | 5.71708E-17 | -8.81636E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.6503 | mm | 0.167 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.7082 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
