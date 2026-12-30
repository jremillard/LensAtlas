# Zoom lens, 12 elements, 14.38 to 140.892 mm, f/3.788 to 4.448

- lens: US6483648B1/example-5
- source: US6483648B1
- example: Example 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.38 to 140.892
- f_number: 3.788 to 4.448
- half_field_deg: 37 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.38 to 140.892 mm at f/3.788 to 4.448, with a half field of
37 to 4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.38 | 3.788 | 37 | 1.2 | 23.4 | 1.255 | 18.979 | 32.049 |
| 2 | 45.601 | 4.113 | 12.15 | 21.673 | 8.401 | 9.983 | 12.957 | 45.198 |
| 3 | 140.892 | 4.448 | 4 | 35 | 1.122 | 38.777 | 1.9 | 41.57 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.941 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 47.142 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -403.678 | 0.178 | air |  |
| 4 | 40.752 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 197.015 | d5 | air |  |
| 6 | 103.184 | 0.85 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 14.488 | 5.565 | air |  |
| 8 | -22.871 | 0.8 | 1.79952 / 42.22 | element 5, asphere |
| 9 | 44.615 | 0.222 | air |  |
| 10 | 46.819 | 5.678 | 1.84666 / 23.78 | element 6 |
| 11 | -14.396 | 0.8 | 1.801 / 34.97 | element 7 |
| 12 | 356.669 | d12 | air |  |
| 13 | infinity | 0.8 | air |  |
| 14 | 21.174 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 15 | -29.161 | d15 | air |  |
| 16 | -50.5 | 1.853 | 1.7859 / 44.2 | element 9 |
| 17 | 258.833 | d17 | air |  |
| 18 | 27.025 | 9.415 | 1.497 / 81.54 | element 10 |
| 19 | -22.418 | 0.8 | 1.84666 / 23.78 | element 11 |
| 20 | -40.505 | 1.2 | air |  |
| 21 | -59.684 | 1.864 | 1.48749 / 70.23 | element 12, asphere |
| 22 | -39.294 | d22 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.0707E-05 | 5.153E-09 | 2.9734E-10 | 0 |
| 8 | 0 | -2.2546E-05 | -9.6101E-08 | -2.4231E-09 | 2.29E-11 |
| 14 | 0 | -2.3976E-05 | -3.036E-08 | 1.5643E-10 | -1.8061E-12 |
| 21 | 0 | -8.4196E-05 | -1.034E-07 | 1.648E-09 | -5.3645E-13 |
| 22 | 0 | -6.2003E-05 | -4.4676E-08 | 1.19E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.38 | mm | 0.0575 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 32.049 | mm | 0.08628 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 45.601 | mm | 0.182 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.198 | mm | 0.273606 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 140.892 | mm | 0.564 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 41.57 | mm | 0.845352 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind surface 7 is printed as 5.000. The value 5.565 was
  calculated; with it all three focal lengths and all image distances agree with the printed ones
  within 0.02 %. The other examples have 5.85 to 5.98 mm there.
- The table was read by an AI from the text of the patent and traced before it was taken.
