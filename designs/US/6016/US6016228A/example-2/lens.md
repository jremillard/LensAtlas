# Zoom lens, 8 elements, 8.9 to 26.7 mm, f/2 to 2.877

- lens: US6016228A/example-2
- source: US6016228A
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.9 to 26.7
- f_number: 2 to 2.877
- half_field_deg: 33.588 to 11.934
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 8 elements and 4
aspheric surfaces. The focal length is 8.9 to 26.7 mm at f/2 to 2.877, with a half field of 33.588
to 11.934 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.9 | 2 | 33.588 | 1 | 21.458 | 14.257 | 7.48 | 7.577 | 2.000113 |
| 2 | 15.4 | 2.382 | 20.245 | 11.686 | 10.772 | 7.512 | 10.686 | 11.116 | 1.999647 |
| 3 | 26.7 | 2.877 | 11.934 | 20.458 | 2 | 2 | 9.897 | 17.417 | 1.999851 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1602 | 6 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -340.7162 | d2 | air |  |
| 3 | 105.0895 | 2 | 1.49241 / 57.66 | element 2 |
| 4 | 10.4665 | 7.7608 | air |  |
| 5 | -29.9386 | 1.505 | 1.49241 / 57.66 | element 3 |
| 6 | 33.9326 | 2.8972 | air | asphere |
| 7 | 43.1092 | 2.5 | 1.84666 / 23.78 | element 4 |
| 8 | 184.303 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 24.1821 | 4.7604 | 1.49241 / 57.66 | element 5, asphere |
| 11 | -30.7507 | 0.15 | air |  |
| 12 | 10.1953 | 4.6184 | 1.56883 / 56.33 | element 6 |
| 13 | 26.5327 | 0.17 | air |  |
| 14 | 32.2596 | 1.1311 | 1.84666 / 23.78 | element 7 |
| 15 | 8.6992 | d15 | air |  |
| 16 | 18.2256 | 4.5 | 1.49241 / 57.66 | element 8, asphere |
| 17 | -27.7589 | d17 | air |  |
| 18 | infinity | 1.6 | 1.5242 / 70.2 | filter or cover plate |
| 19 | infinity | 2.63 | 1.54425 / 67 | filter or cover plate |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 1 | 1.5 / 60 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.1011E-06 | -4.1613E-09 | 1.1957E-11 | -1.5633E-14 |
| 6 | 0 | -4.6385E-05 | -5.6702E-08 | 2.8259E-09 | -2.5546E-11 |
| 10 | 0 | -3.2121E-05 | 5.1978E-10 | -2.2641E-10 | 8.2732E-13 |
| 16 | 0 | -3.1628E-05 | 1.5533E-08 | 1.6602E-10 | -3.2434E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 15.4 | mm | 0.0616 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 26.7 | mm | 0.107 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
