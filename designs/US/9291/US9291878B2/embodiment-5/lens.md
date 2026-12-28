# Camera lens, 14 elements, 41.651 mm, f/1.28

- lens: US9291878B2/embodiment-5
- source: US9291878B2
- example: Embodiment 5, TABLE-US-00029 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.651
- f_number: 1.28
- half_field_deg: 14.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus and camera system". It has 14 elements and 2
aspheric surfaces. The focal length is 41.651 mm at f/1.28, with a half field of 14.71 degrees.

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
- Half field: 14.7073 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.5508 | 5.7078 | 2.00069 / 25.5 | element 1 |
| 2 | -407.4695 | 0.4 | air |  |
| 3 | 23.7493 | 4.0893 | 1.91082 / 35.2 | element 2 |
| 4 | 26.6173 | 3.1943 | air |  |
| 5 | 104.0316 | 0.85 | 1.71736 / 29.5 | element 3 |
| 6 | 21.7306 | 6.8715 | air |  |
| 7 | -41.7509 | 0.85 | 1.74077 / 27.8 | element 4 |
| 8 | 32.1161 | 6.081 | 1.72916 / 54.7 | element 5 |
| 9 | -44.9242 | 2.1267 | air |  |
| 10 | -23.7707 | 1.1332 | 1.738 / 32.3 | element 6 |
| 11 | 555.7835 | 5.7337 | 1.91082 / 35.2 | element 7 |
| 12 | -32.9039 | 0.7 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 35.5272 | 4.857 | 1.7701 / 49.7 | element 8, asphere |
| 15 | -251.6466 | 1.6489 | air |  |
| 16 | 357.6009 | 0.8 | 1.64769 / 33.8 | element 9 |
| 17 | 24.441 | 7.2205 | air |  |
| 18 | 21.8767 | 2.3888 | 1.497 / 81.6 | element 10 |
| 19 | 26.4049 | 2.4748 | air |  |
| 20 | 31.6608 | 3.28 | 1.7701 / 49.7 | element 11, asphere |
| 21 | 350.8878 | 0.6781 | air |  |
| 22 | 41.3662 | 1.0176 | 1.58144 / 40.9 | element 12 |
| 23 | 19.2335 | 3.2914 | air |  |
| 24 | 48.259 | 4.9831 | 1.91082 / 35.2 | element 13 |
| 25 | -29.5653 | 0.9 | 1.72047 / 34.7 | element 14 |
| 26 | 125.0004 | 14.8222 | air |  |
| 27 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | -0.632271 | -1.42435E-07 | 4.80045E-10 | -4.47091E-11 | 6.57429E-13 | -4.36493E-15 | 1.40294E-17 | -1.77567E-20 |
| 20 | -1.19401 | 2.50312E-06 | -6.28166E-09 | 2.11966E-10 | -3.72303E-12 | 2.97405E-14 | -1.15161E-16 | 1.7407E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.6508 | mm | 0.167 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.7073 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
