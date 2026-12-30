# Zoom lens, 4 elements, 28.97 to 77.49 mm, f/6.8 to 9.3

- lens: US5642231A/example-1
- source: US5642231A
- example: Table 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 77.49
- f_number: 6.8 to 9.3
- half_field_deg: 36.6 to 15.6
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Compact 3X zoom lens". It has 4 elements and 4
aspheric surfaces. The focal length is 28.97 to 77.49 mm at f/6.8 to 9.3, with a half field of 36.6
to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the middle wavelength of the patent, Abbe number at
  the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- For the aspheric surfaces the patent prints the curvature C; the radius here is 1/C. Its terms D,
  E, F and G belong to y^4 to y^10.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 28.97 | 6.8 | 36.6 | 10.567 | 7.99 |
| 2 | 47.47 | 7.9 | 24.3 | 5.048 | 25.63 |
| 3 | 77.49 | 9.3 | 15.6 | 1.7 | 54.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.6169977362 | 1.66 | 1.844 / 23.8 | element 1, asphere |
| 2 | -36.4262895817 | 1.736 | air | asphere |
| 3 | 66.447 | 5.892 | 1.552 / 63.5 | element 2 |
| 4 | -10.541 | 1.327 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -73.4748458865 | 3.517 | 1.59 / 30.9 | element 3, asphere |
| 7 | -17.2192911162 | 2.412 | air | asphere |
| 8 | -8.995 | 1.254 | 1.804 / 39.6 | element 4 |
| 9 | -99.5818 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.1415E-04 | 1.0454E-05 | -3.043E-07 | 4.2687E-09 |
| 2 | 0 | -4.4582E-05 | 1.1987E-05 | -3.0619E-07 | 5.166E-09 |
| 6 | 0 | 1.9217E-05 | 3.1493E-07 | 7.2253E-09 | -1.6193E-10 |
| 7 | 3.0955 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.2 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.99 | mm | 0.2 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 47.47 | mm | 0.2 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.63 | mm | 0.2 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 77.49 | mm | 0.2 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.27 | mm | 0.2 | printed | Table 1 in text.md |
| front_group | focal length of surfaces 1 to 4 |  | 20.74 | mm | 0.1 | printed | note 2 in text.md |
| rear_group | focal length of the lenses behind the stop |  | -19.78 | mm | 0.15 | printed | note 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices have three decimals only, so the lengths are up to 0.5 % longer than printed.
- The table prints "D" instead of "C" in front of the curvature of surface 6 (-0.0580744).
- The patent numbers the lens surfaces 1 to 8; the stop is surface 5 here and the numbers behind it
  are one higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
