# Zoom lens, 7 elements, 8.9 to 26.7 mm, f/2.803 to 4.352

- lens: US6016228A/example-4
- source: US6016228A
- example: Example 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.9 to 26.7
- f_number: 2.803 to 4.352
- half_field_deg: 33.979 to 11.714
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 8.9 to 26.7 mm at f/2.803 to 4.352, with a half field of
33.979 to 11.714 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.9 | 2.803 | 33.979 | 1.686 | 17.393 | 14.398 | 5.422 | 14.789 | 2.00047 |
| 2 | 15.4 | 3.273 | 19.754 | 11.413 | 7.667 | 8.43 | 7.135 | 19.045 | 1.999626 |
| 3 | 26.7 | 4.352 | 11.714 | 17.062 | 2 | 2 | 6.302 | 26.325 | 2.000051 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4208 | 6 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -123.0099 | d2 | air |  |
| 3 | 69.5577 | 1.6 | 1.6968 / 55.53 | element 2 |
| 4 | 14.2834 | 6.2586 | air |  |
| 5 | -21.175 | 2 | 1.49241 / 57.66 | element 3 |
| 6 | 21.5395 | 4.0013 | air |  |
| 7 | 27.4483 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 61.9967 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.1242 | 6.4751 | 1.49241 / 57.66 | element 5, asphere |
| 11 | -33.1255 | 0.15 | air |  |
| 12 | 37.2082 | 1 | 1.84666 / 23.78 | element 6 |
| 13 | 11.0517 | d13 | air |  |
| 14 | 19.5986 | 4.5 | 1.49241 / 57.66 | element 7, asphere |
| 15 | -24.6901 | d15 | air |  |
| 16 | infinity | 1.14 | 1.54771 / 62.84 | filter or cover plate |
| 17 | infinity | 0.81 | 1.54771 / 62.84 | filter or cover plate |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 1.6 | 1.514 / 75 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.5737E-06 | 3.4236E-09 | 3.3566E-12 | -2.4726E-14 |
| 10 | 0 | -1.2078E-04 | -9.4584E-07 | 8.7354E-09 | -1.7356E-10 |
| 14 | 0 | -4.3466E-05 | -1.1251E-07 | 3.8242E-09 | -3.8018E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 15.4 | mm | 0.0616 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 26.7 | mm | 0.107 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 3 is printed 63.5577. With it the focal lengths are 9.028, 15.578 and 26.831
  instead of 8.9, 15.4 and 26.7, and the image moves. 69.5577 gives all three within 0.002 % and one
  image plane, 2.000 behind the last plate as in the other examples. It is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
