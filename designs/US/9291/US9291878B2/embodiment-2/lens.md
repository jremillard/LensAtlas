# Camera lens, 14 elements, 41.651 mm, f/1.24

- lens: US9291878B2/embodiment-2
- source: US9291878B2
- example: Embodiment 2, TABLE-US-00008 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.651
- f_number: 1.24
- half_field_deg: 14.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus and camera system". It has 14 elements and 2
aspheric surfaces. The focal length is 41.651 mm at f/1.24, with a half field of 14.71 degrees.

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
- Half field: 14.7084 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.2411 | 7.861 | 2.00069 / 25.5 | element 1 |
| 2 | -454.064 | 0.4 | air |  |
| 3 | 23.5 | 4.0805 | 1.91082 / 35.2 | element 2 |
| 4 | 26.0837 | 3.2864 | air |  |
| 5 | 94.7344 | 0.85 | 1.71736 / 29.5 | element 3 |
| 6 | 21.2381 | 7.3181 | air |  |
| 7 | -39.8154 | 0.85 | 1.74077 / 27.8 | element 4 |
| 8 | 30.6273 | 6.3905 | 1.72916 / 54.7 | element 5 |
| 9 | -44.5194 | 2.4192 | air |  |
| 10 | -22.7394 | 0.85 | 1.738 / 32.3 | element 6 |
| 11 | -1257.0165 | 5.2801 | 1.91082 / 35.2 | element 7 |
| 12 | -30.2905 | 0.7 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 34.6515 | 5.0354 | 1.7701 / 49.7 | element 8, asphere |
| 15 | -258.0934 | 1.7146 | air |  |
| 16 | 526.4193 | 0.8 | 1.64769 / 33.8 | element 9 |
| 17 | 24.441 | 7.1539 | air |  |
| 18 | 21.8726 | 2.4174 | 1.497 / 81.6 | element 10 |
| 19 | 26.4049 | 2.5486 | air |  |
| 20 | 32.2448 | 3.28 | 1.7701 / 49.7 | element 11, asphere |
| 21 | 334.0803 | 0.6926 | air |  |
| 22 | 51.6987 | 0.8 | 1.58144 / 40.9 | element 12 |
| 23 | 20.0407 | 3.1448 | air |  |
| 24 | 44.7317 | 5.5182 | 1.91082 / 35.2 | element 13 |
| 25 | -28.1 | 0.9 | 1.72047 / 34.7 | element 14 |
| 26 | 175.0114 | 14.7085 | air |  |
| 27 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | -1.21441 | 1.69261E-06 | -2.97759E-10 | -1.18197E-11 | 1.53249E-13 | -8.86678E-16 | 2.69151E-18 | -3.39814E-21 |
| 20 | -0.700895 | 3.7304E-07 | -2.5157E-10 | -8.48385E-11 | 2.42112E-12 | -2.98471E-14 | 1.53718E-16 | -2.79807E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.6506 | mm | 0.167 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.7084 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
