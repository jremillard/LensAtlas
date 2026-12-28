# Wide-angle lens, 6 elements, 4.21 mm, f/1.65

- lens: US10539760B2/embodiment-3
- source: US10539760B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 1.65
- half_field_deg: 63.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length
is 4.21 mm at f/1.65, with a half field of 63.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.678 | 1.2 | 1.804 / 46.5 | element 1 |
| 2 | 4.279 | 4.474 | air |  |
| 3 | -4.896 | 2.561 | 1.657 / 21.2 | element 2, asphere |
| 4 | -7.028 | 0.1 | air | asphere |
| 5 | 10.568 | 3 | 1.804 / 46.5 | element 3 |
| 6 | -27.22 | 1.829 | air |  |
| 7 | infinity | 1.078 | air | stop |
| 8 | 7.377 | 2.35 | 1.534 / 55.9 | element 4, asphere |
| 9 | -7.282 | -0.439 | air | asphere |
| 10 | infinity | 0.539 | air |  |
| 11 | -111.885 | 1.052 | 1.657 / 21.2 | element 5, asphere |
| 12 | 5.058 | 0.192 | air | asphere |
| 13 | 23.111 | 1.782 | 1.534 / 55.9 | element 6, asphere |
| 14 | -10.814 | 2 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 2.087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.019837 | 1.3641E-03 | 3.6003E-05 | 8.8546E-07 | 0 |
| 4 | -4.5223 | -7.6415E-04 | 4.7067E-05 | -7.8002E-07 | 0 |
| 8 | 2.7464 | 8.8365E-04 | 3.51E-06 | -6.3775E-06 | 0 |
| 9 | -2.5493 | -3.2397E-03 | 1.7601E-03 | -2.5194E-04 | 1.1356E-05 |
| 11 | 99 | -1.7139E-02 | 3.0129E-03 | -3.1224E-04 | 1.2876E-05 |
| 12 | -4.6769 | -5.8868E-04 | 1.3431E-04 | -1.8861E-06 | 1.9005E-07 |
| 13 | 33.221 | 1.4592E-02 | -1.8755E-03 | 1.4204E-04 | -4.5094E-06 |
| 14 | 8.0118 | 4.8868E-03 | 1.0212E-04 | 8.3212E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.68 | mm | 0.0534 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -46.89 | mm | 0.375 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.81 | mm | 0.0785 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.27 | mm | 0.0582 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.34 | mm | 0.0587 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.06 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
