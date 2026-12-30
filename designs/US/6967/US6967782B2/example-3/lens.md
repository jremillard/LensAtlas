# Wide and fast zoom lens for an electronic camera, 7-21 mm, f/2, example 3

- lens: US6967782B2/example-3
- source: US6967782B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.0005 to 20.9993
- f_number: 2.0065 to 3.1714
- half_field_deg: 38.15 to 14.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 16 elements and 3 aspheric
surfaces. The focal length is 7.0005 to 20.9993 mm at f/2.0065 to 3.1714, with a half field of 38.15
to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d22 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.0005 | 2.0065 | 38.15 | 36.75134 | 2.1 | 13.52469 | 3 | 2.4 | -0.0003014232 |
| 2 | 13.701 | 2.4932 | 21.85 | 10.47951 | 7.73013 | 7.89458 | 2.74156 | 8.28852 | -0.0005108894 |
| 3 | 20.9993 | 3.1714 | 14.7 | 3 | 13.62471 | 2 | 3.14885 | 13.77585 | -0.0008094201 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.3117 | 6 | 1.7725 / 49.6 | element 1 |
| 2 | -647.7642 | 0.2 | air |  |
| 3 | 34.6031 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 12.8763 | 8.3 | air |  |
| 5 | -29.0939 | 1.5 | 1.60311 / 60.64 | element 3, asphere |
| 6 | 24.5673 | 6 | air |  |
| 7 | 20.3537 | 3.5 | 1.84666 / 23.78 | element 4 |
| 8 | 21.067 | d8 | air |  |
| 9 | -73.872 | 0.9 | 1.84666 / 23.78 | element 5 |
| 10 | 137.3763 | 5 | 1.56384 / 60.67 | element 6 |
| 11 | -22.2244 | 0.2 | air |  |
| 12 | 23.9564 | 5 | 1.6968 / 55.53 | element 7, asphere |
| 13 | -52.6886 | d13 | air |  |
| 14 | infinity | 2.7647 | air | stop |
| 15 | -23.1171 | 2.5 | 1.80518 / 25.42 | element 8 |
| 16 | -14.0414 | 1 | 1.56384 / 60.67 | element 9 |
| 17 | 49.9769 | 2 | air |  |
| 18 | -37.0848 | 1 | 1.6968 / 55.53 | element 10 |
| 19 | 288.8888 | d19 | air |  |
| 20 | -49.2028 | 1.2 | 1.84666 / 23.78 | element 11 |
| 21 | 24.5909 | 5 | 1.618 / 63.33 | element 12 |
| 22 | -16.7878 | d22 | air |  |
| 23 | 24.1755 | 4.5 | 1.6935 / 53.34 | element 13, asphere |
| 24 | 656.8776 | d24 | air |  |
| 25 | infinity | 17 | 1.51633 / 64.14 | element 14 |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 1.6 | 1.54771 / 62.84 | element 15 |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 0.75 | 1.52249 / 59.84 | element 16 |
| 30 | infinity | 1.3405 | air |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 1.7182E-05 | -1.9444E-07 | 0 |
| 12 | 0 | -8.0315E-06 | -2.8569E-08 | -2.3674E-11 |
| 23 | 0 | -1.2957E-05 | 6.4404E-08 | -3.1086E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.0005 | mm | 0.028 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 13.701 | mm | 0.0548 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 20.9993 | mm | 0.084 | printed | Example 3 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.01 | printed | the table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last rows are the prism, filters and cover glass of the camera. The patent also prints spaces
  for an object at 200 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
