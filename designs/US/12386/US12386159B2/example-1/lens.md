# Zoom lens, 16 elements, 10.3 to 21.5 mm, f/4.58461 to 5.66887

- lens: US12386159B2/example-1
- source: US12386159B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 21.5
- f_number: 4.58461 to 5.66887
- half_field_deg: 27.60117 to 16.46953
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements and 3 aspheric surfaces. The focal
length is 10.3 to 21.5 mm at f/4.58461 to 5.66887, with a half field of 27.6 to 16.47 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 | d19 | d21 | d23 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.58461 | 27.60117 | 32.8753 | 5.0342 | 1.49446 | 0.69387 | 8.45918 | 20.65256 | 0.102043 |
| 2 | 13.01 | 4.97276 | 23.91574 | 20.3228 | 3.80869 | 1.80677 | 0.29529 | 7.54262 | 25.30779 | 0.10497 |
| 3 | 21.5 | 5.66887 | 16.46953 | 2 | 2.76786 | 3.48694 | 2.00441 | 5.2728 | 36.31931 | 0.1194 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.0078 | 2.4 | 1.7725 / 49.61 | element 1 |
| 2 | 17.8896 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 13.0203 | 10.39 | air | asphere |
| 4 | 69.5573 | 0.2 | 1.55389 / 38.09 | element 3, asphere |
| 5 | 74.5519 | 1.5 | 1.7725 / 49.61 | element 4 |
| 6 | 25.3147 | 4.66 | air |  |
| 7 | 120 | 1.3 | 1.7725 / 49.61 | element 5 |
| 8 | 31.6192 | 3.48 | air |  |
| 9 | 32.2527 | 4.63 | 1.71736 / 29.58 | element 6 |
| 10 | -749.923 | d10 | air |  |
| 11 | 16.9525 | 2.04 | 1.72825 / 28.38 | element 7 |
| 12 | 55.8636 | 0.8 | 1.91082 / 35.25 | element 8 |
| 13 | 12.8077 | 1.51 | air |  |
| 14 | 14.4747 | 2.31 | 1.5168 / 63.88 | element 9 |
| 15 | -90.0426 | 1.86 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 23.0619 | 2.94 | 1.53172 / 48.78 | element 10 |
| 18 | -15.5169 | 0.9 | 1.90366 / 31.27 | element 11 |
| 19 | -26.4746 | d19 | air |  |
| 20 | -831.453 | 0.8 | 1.91082 / 35.25 | element 12 |
| 21 | 25.1602 | d21 | air |  |
| 22 | 16.4236 | 1.61 | 1.5168 / 63.88 | element 13 |
| 23 | 30.0899 | d23 | air |  |
| 24 | -59.9852 | 1.35 | 1.5311 / 55.91 | element 14 |
| 25 | -33.4579 | 0.5 | air | asphere |
| 26 | 78.9399 | 0.8 | 1.91082 / 35.25 | element 15 |
| 27 | 19.5552 | 4.48 | 1.48749 / 70.24 | element 16 |
| 28 | -44.7036 | d28 | air |  |
| 29 | infinity | 2 | 1.5168 / 63.88 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.9056 | -9.4E-06 | -1.18E-08 | 3.95E-11 | 5.57E-13 |
| 4 | -26.413 | -4.18E-06 | 2.67E-08 | 1.51E-10 | -2.82E-13 |
| 25 | 0 | 6.81E-05 | 4.87E-07 | -4.55E-09 | 5.03E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.0412 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.01 | mm | 0.052 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 21.5 | mm | 0.086 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.1 | mm | 0.02 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.1 | mm | 0.02 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.1 | mm | 0.02 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
