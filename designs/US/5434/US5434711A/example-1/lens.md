# Zoom lens, 4 elements, 39.18 to 101.99 mm, f/4 to 8.3

- lens: US5434711A/example-1
- source: US5434711A
- example: Example 1, tables 1 to 3 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.18 to 101.99
- f_number: 4 to 8.3
- half_field_deg: 29 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 39.18 to 101.99 mm at f/4 to 8.3, with a half
field of 29 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 39.18 | 4 | 29 | 4.02 | 19.46 | 8.83 |
| 2 | 70.29 | 6 | 17.1 | 12.71 | 10.77 | 29.76 |
| 3 | 101.99 | 8.3 | 12 | 16.79 | 6.69 | 50.42 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.458 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | -86.809 | 3.12 | air |  |
| 3 | 19.566 | 4.65 | 1.48749 / 70.2 | element 2, asphere |
| 4 | -474.488 | d4 | air |  |
| 5 | -24.839 | 7 | 1.56907 / 71.3 | element 3, asphere |
| 6 | -13.422 | d6 | air | asphere |
| 7 | -14.767 | 1.5 | 1.72916 / 54.7 | element 4 |
| 8 | -97.699 | d8 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.48935E-06 | 1.07166E-08 | -1.447E-11 |
| 5 | 0 | -1.46059E-04 | -1.73594E-07 | -2.47105E-08 |
| 6 | 0 | -3.26389E-05 | -6.76378E-07 | 1.50118E-08 |
| 8 | 0 | -2.3804E-05 | -4.75656E-08 | -1.61289E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.18 | mm | 0.157 | printed | Example 1, tables 1 to 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.83 | mm | 0.23508 | printed | Example 1, tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 70.29 | mm | 0.281 | printed | Example 1, tables 1 to 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.76 | mm | 0.42174 | printed | Example 1, tables 1 to 3 in text.md |
| f_3 | focal length | position 3 | 101.99 | mm | 0.408 | printed | Example 1, tables 1 to 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.42 | mm | 0.61194 | printed | Example 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 5 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- A8 of surface 6 is printed as "0.150118 x 10-7" and read as 0.150118 x 10^-7.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.025 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
