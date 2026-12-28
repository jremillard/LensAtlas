# Camera lens, 11 elements, 29.21 mm, f/2.9

- lens: US12474551B2/example-2
- source: US12474551B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.21
- f_number: 2.9
- half_field_deg: 24.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 6 aspheric surfaces. The focal length is 29.21 mm at f/2.9, with a half field of
24.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.20363 | 1 | 1.51633 / 64.06 | element 1, asphere |
| 2 | 8.84043 | 2.195 | air | asphere |
| 3 | 76.50126 | 0.82 | 1.62041 / 60.29 | element 2 |
| 4 | 17.94823 | 2.376 | 1.7552 / 27.53 | element 3 |
| 5 | -363.8454 | 2 | air |  |
| 6 | infinity | 5.947 | air | stop |
| 7 | 94.45673 | 4.116 | 1.497 / 81.54 | element 4 |
| 8 | -13.94981 | 1.813 | air |  |
| 9 | -11.84105 | 1.001 | 1.71736 / 29.5 | element 5 |
| 10 | 30.49914 | 4.542 | 1.53775 / 74.7 | element 6 |
| 11 | -18.07418 | 0.514 | air |  |
| 12 | 35.38398 | 4.997 | 1.67686 / 54.8 | element 7, asphere |
| 13 | -15.89755 | 2 | air | asphere |
| 14 | -336.40992 | 2.137 | 1.98613 / 16.48 | element 8 |
| 15 | -35.56214 | 0.529 | air |  |
| 16 | -39.65745 | 1.804 | 1.51633 / 64.14 | element 9 |
| 17 | -25.44229 | 0.85 | 1.90043 / 37.37 | element 10 |
| 18 | 16.25033 | 11.103 | air |  |
| 19 | 249.88692 | 4.002 | 1.58313 / 59.38 | element 11, asphere |
| 20 | -46.26702 | 15.446 | air | asphere |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.084 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4788034E-04 | 0 | -5.5884692E-06 | 0 | 1.432432E-07 | 0 | -2.4642472E-09 |
| 2 | 0 | 1.079783E-04 | 0 | -5.2823446E-06 | 0 | 3.5459254E-08 | 0 | 2.5556827E-09 |
| 12 | 0 | -2.4949955E-05 | 0 | 1.5179484E-07 | 0 | -1.5602022E-09 | 0 | -9.5020633E-11 |
| 13 | 0 | 4.4783325E-05 | 0 | 1.5374227E-07 | 0 | -4.5184911E-09 | 0 | 3.9887922E-11 |
| 19 | 0 | 1.3694908E-05 | 2.8271635E-07 | -4.4295197E-08 | 2.0878762E-09 | 1.0686059E-10 | -7.9030083E-12 | -7.5046195E-13 |
| 20 | 0 | 1.7439327E-05 | -3.3960117E-07 | 8.2788177E-09 | 4.6960385E-09 | -4.4123357E-10 | -2.8559426E-12 | -4.1356693E-13 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.1130333E-11 | 0 | -5.5493747E-15 | 0 | -7.8781433E-16 | 0 |
| 2 | 0 | -1.3952316E-10 | 0 | 2.8366966E-12 | 0 | -2.2421138E-14 | 0 |
| 12 | 0 | 2.9332264E-12 | 0 | -3.2086009E-14 | 0 | 1.1693595E-16 | 0 |
| 13 | 0 | 2.6545658E-13 | 0 | -6.2628824E-15 | 0 | 2.0410709E-17 | 0 |
| 19 | 3.994896E-14 | -3.3936653E-15 | 3.568642E-17 | 3.7528079E-17 | -6.3644724E-18 | 4.3606782E-20 | 1.3240476E-20 |
| 20 | 8.774373E-15 | 5.9267939E-16 | -1.0246854E-16 | 3.9021976E-17 | 1.7136237E-18 | -3.5264233E-19 | -1.5258323E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 |
| 19 | 2.8268675E-21 | 3.2062063E-23 | -9.4954975E-25 |
| 20 | -6.5241468E-22 | 2.2996167E-22 | 6.0848408E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.21 | mm | 0.117 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.85 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
