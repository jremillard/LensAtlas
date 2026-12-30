# Camera lens, 7 elements, 9.938 mm, f/1.3

- lens: US12782687B2/embodiment-4
- source: US12782687B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.938
- f_number: 1.3
- half_field_deg: 44.305
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens comprising
seven lenses". It has 7 elements and 4 aspheric surfaces. The focal length is 9.938 mm at f/1.3,
with a half field of 44.305 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.956 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.252 | 8.532 | 2.1042 / 17.02 | element 1 |
| 2 | 7.587 | 10.273 | air |  |
| 3 | -86.459 | 5.189 | 1.74 / 28.29 | element 2 |
| 4 | -1296.88 | 0.19 | air |  |
| 5 | 14.129 | 3.533 | 1.9037 / 31.32 | element 3 |
| 6 | -26.542 | 2.883 | air |  |
| 7 | -10.96 | 1.834 | 1.8467 / 23.83 | element 4 |
| 8 | -24.292 | 0.196 | air |  |
| 9 | 25.621 | 2.5 | 1.9108 / 35.26 | element 5 |
| 10 | -52.286 | 1.199 | air |  |
| 11 | 27.734 | 2.866 | 1.8061 / 40.73 | element 6, asphere |
| 12 | 28.539 | 2.402 | air | asphere |
| 13 | 11.226 | 2.295 | 1.8061 / 40.73 | element 7, asphere |
| 14 | 10.622 | 1.715 | air | asphere |
| 15 | infinity | 0.5 | 1.4585 / 67.82 |  |
| 16 | infinity | 1.194 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | -96.464 | 6.2496E-05 | -3.6998E-06 | 2.2072E-08 | -8.2547E-10 | 8.8536E-12 | -2.1121E-13 | -5.5385E-16 |
| 12 | -153.51 | -9.1973E-05 | 2.7279E-06 | -2.379E-08 | -2.1343E-11 | -1.7875E-11 | -4.3287E-14 | -1.1874E-15 |
| 13 | -12.084 | -7.3405E-04 | -9.9341E-06 | 1.68E-07 | -1.7911E-09 | 3.0219E-11 | -1.6264E-13 | -3.6488E-15 |
| 14 | -6.8598 | -6.9922E-04 | -7.0965E-07 | 1.0421E-07 | -1.0453E-09 | 1.6217E-11 | -2.5703E-13 | 8.8356E-16 |

| surface | A18 | A20 |
|---|---|---|
| 11 | 3.0697E-17 | -5.7859E-19 |
| 12 | 8.3538E-18 | 2.3131E-19 |
| 13 | -1.2038E-16 | -4.8431E-18 |
| 14 | -3.3521E-18 | 1.1351E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.938 | mm | 0.0398 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Image height 4.8075 mm (half of the printed image circle).
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. It had taken the focal length of embodiment 5.
- The printed distance puts the stop 0.577 mm in front of surface 6, inside element 3. The text
  says that it is between the third and the fourth lens.
- **Doubtful values:** `f` (calculated 9.611). The figures of the patent are for 930 to 950 nm,
  where the indices are lower. The table prints the indices at the d line only.
