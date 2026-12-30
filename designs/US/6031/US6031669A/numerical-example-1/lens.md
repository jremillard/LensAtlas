# Zoom lens, 8 elements, 38.8047 to 110.5116 mm, f/4.3 to 8.1

- lens: US6031669A/numerical-example-1
- source: US6031669A
- example: TABLES 1 to 5 (Numerical Example 1) in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8047 to 110.5116
- f_number: 4.3 to 8.1
- half_field_deg: 29.9 to 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 38.8047 to 110.5116 mm at f/4.3 to 8.1, with a half field of 29.9 to
10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 38.8047 | 4.3 | 29.9 | 1.8467 | 5.2744 | 18.2712 | 10.6744 |
| 2 | 75.3488 | 6.2 | 15.65 | 13.8498 | 2.1059 | 7.2857 | 30.9922 |
| 3 | 110.5116 | 8.1 | 10.9 | 15.8647 | 1.507 | 1.8837 | 56.2388 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.0869 | 3.893 | 1.5186 / 69.98 | element 1 |
| 2 | -77.9184 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -374.3615 | d3 | air |  |
| 4 | -35.9139 | 1.256 | 1.7481 / 52.3 | element 3 |
| 5 | 12.8896 | 0.879 | air |  |
| 6 | 14.1455 | 1.884 | 1.86074 / 23.01 | element 4 |
| 7 | 33.2668 | d7 | air |  |
| 8 | infinity | 2.512 | air | stop |
| 9 | 26.2085 | 4.019 | 1.5186 / 69.98 | element 5, asphere |
| 10 | -8.5578 | 1.507 | 1.80518 / 25.35 | element 6 |
| 11 | -13.0283 | d11 | air |  |
| 12 | -34.9909 | 2.888 | 1.80518 / 25.35 | element 7, asphere |
| 13 | -21.7564 | 4.019 | air |  |
| 14 | -14.2192 | 1.507 | 1.77279 / 49.45 | element 8 |
| 15 | -133.1266 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -5.2951E-05 | 6.256E-07 | -2.317E-08 | 3.9648E-10 |
| 12 | 0 | 1.6089E-05 | -8.0269E-08 | 9.7383E-10 | -1.3151E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8047 | mm | 0.155 | printed | TABLES 1 to 5 (Numerical Example 1) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.6744 | mm | 0.2328282 | printed | TABLES 1 to 5 (Numerical Example 1) in text.md |
| f_2 | focal length | position 2 | 75.3488 | mm | 0.301 | printed | TABLES 1 to 5 (Numerical Example 1) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.9922 | mm | 0.4520928 | printed | TABLES 1 to 5 (Numerical Example 1) in text.md |
| f_3 | focal length | position 3 | 110.5116 | mm | 0.442 | printed | TABLES 1 to 5 (Numerical Example 1) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.2388 | mm | 0.6630696 | printed | TABLES 1 to 5 (Numerical Example 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent numbers the surfaces 12 to 25; here they run from 1 to 15.
- For a near object at the magnification -1/30 the last lens group moves forward by 1.7533, 0.8618,
  0.5447 mm at the three positions; the object is then 1122.46, 2233.74, 3299.44 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
