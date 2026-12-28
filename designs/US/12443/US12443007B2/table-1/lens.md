# Wide-angle lens, 11 elements, 8.245 mm, f/3.6

- lens: US12443007B2/table-1
- source: US12443007B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.245
- f_number: 3.6
- half_field_deg: 61.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements and 6 aspheric surfaces. The focal length is 8.245 mm at f/3.6, with a half field of
61.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.31611 | 1 | 1.64 / 60.08 | element 1 |
| 2 | 13.1579 | 2 | air |  |
| 3 | 29.47403 | 2 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 11.41031 | 4.189 | air | asphere |
| 5 | 33.85309 | 1 | 1.497 / 81.61 | element 3 |
| 6 | 9.64903 | 5.29 | air |  |
| 7 | 79.97125 | 1.912 | 1.68948 / 31.02 | element 4, asphere |
| 8 | -31.88721 | 1.5 | air | asphere |
| 9 | -129.82787 | 5.652 | 1.53996 / 59.46 | element 5 |
| 10 | 15.35252 | 6.006 | 1.52841 / 76.45 | element 6 |
| 11 | -15.86867 | 0.75 | air |  |
| 12 | infinity | 6.858 | air | stop |
| 13 | 56.42018 | 1.345 | 1.91082 / 35.25 | element 7 |
| 14 | 10.34556 | 3.123 | 1.7495 / 35.33 | element 8 |
| 15 | 43.42567 | 0.1 | air |  |
| 16 | 18.66865 | 5.643 | 1.4971 / 81.56 | element 9, asphere |
| 17 | -15.98781 | 0.1 | air | asphere |
| 18 | 32.53082 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 11.11491 | 7.426 | 1.497 / 81.61 | element 11 |
| 20 | -45.34171 | 9.6 | air |  |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 2.329 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.1828316E-04 | -1.6229715E-05 | -1.1899634E-06 | 6.9928956E-08 | 6.5692759E-09 | -3.8726298E-11 | -3.2338945E-11 |
| 4 | 0 | 1.427926E-04 | -9.3980682E-06 | -1.3213442E-06 | -2.9808333E-08 | -1.1042903E-08 | 1.1461441E-09 | 2.351889E-10 |
| 7 | 0 | -2.5328517E-04 | 0 | 1.751774E-06 | 0 | 2.0597617E-08 | 0 | -1.8405069E-10 |
| 8 | 0 | -1.687825E-04 | 0 | 1.7114963E-06 | 0 | 4.8979619E-09 | 0 | -1.2961657E-10 |
| 16 | 0 | 5.6317909E-06 | 0 | -9.2577997E-08 | 0 | 4.3961119E-10 | 0 | -2.0075502E-11 |
| 17 | 0 | 1.0552321E-04 | 0 | -2.8300559E-07 | 0 | 2.1421643E-09 | 0 | -4.4004649E-11 |

| surface | A11 | A12 |
|---|---|---|
| 3 | 1.2008502E-12 | 4.1315047E-14 |
| 4 | -5.4981548E-12 | -9.5738019E-13 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 16 | 0 | 0 |
| 17 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.245 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.808 | mm | 0.0552 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
