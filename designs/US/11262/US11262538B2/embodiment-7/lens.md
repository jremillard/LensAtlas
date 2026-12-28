# Wide-angle lens, 7 elements, 1.85 mm, f/2

- lens: US11262538B2/embodiment-7
- source: US11262538B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 2
- half_field_deg: 94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing unit and electronic device". It has 7 elements and 10 aspheric surfaces. The focal
length is 1.85 mm at f/2, with a half field of 94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.049 | 0.95 | 1.804 / 46.6 | element 1 |
| 2 | 3.237 | 1.542 | air |  |
| 3 | 7.88 | 0.65 | 1.544 / 55.9 | element 2, asphere |
| 4 | 3.108 | 2.002 | air | asphere |
| 5 | -2.615 | 0.71 | 1.544 / 55.9 | element 3, asphere |
| 6 | 7.048 | 0.386 | air | asphere |
| 7 | infinity | -0.336 | air |  |
| 8 | 2.656 | 1.873 | 1.582 / 30.2 | element 4, asphere |
| 9 | -2.757 | 0.427 | air | asphere |
| 10 | infinity | 0.372 | air | stop |
| 11 | 14.742 | 0.871 | 1.639 / 23.5 | element 5, asphere |
| 12 | 1.234 | 0.03 | 1.485 / 53.2 | element 6, asphere |
| 13 | 1.142 | 3.23 | 1.544 / 55.9 | element 7, asphere |
| 14 | -2.91 | 0.8 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 2.633 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 5.0682 | 5.201E-03 | -1.7891E-03 | 1.9485E-04 | -7.2176E-06 |
| 4 | -1.9213 | 1.0399E-02 | -2.8216E-03 | 2.4452E-04 | 3.2255E-05 |
| 5 | -0.30021 | 2.0303E-02 | -5.4447E-03 | 1.018E-03 | -1.1445E-04 |
| 6 | -35.366 | 3.8083E-02 | -1.3645E-02 | 9.6639E-04 | 0 |
| 8 | -1.4367 | 9.9618E-03 | -3.5582E-03 | 4.7984E-04 | 0 |
| 9 | -4.5305 | 5.8643E-03 | 2.4719E-04 | 4.5695E-04 | 0 |
| 11 | 41.76 | 2.1997E-02 | -1.2883E-02 | 3.2395E-03 | -4.0252E-04 |
| 12 | -0.85109 | -1.4206E-02 | -6.1092E-03 | 1.2112E-04 | -9.0798E-05 |
| 13 | -3.2158 | 7.9724E-02 | -1.7646E-02 | 1.935E-04 | 2.0976E-05 |
| 14 | -6.3266 | -2.2822E-02 | 5.7088E-03 | -9.993E-04 | 8.9125E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.91 | mm | 0.0793 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 2.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
