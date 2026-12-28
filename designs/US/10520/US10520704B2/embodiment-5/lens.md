# Miniature camera lens, 7 elements, 4.88 mm, f/1.55

- lens: US10520704B2/embodiment-5
- source: US10520704B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 1.55
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image
capturing apparatus and electronic device". It has 7 elements and 12 aspheric surfaces. The focal
length is 4.88 mm at f/1.55, with a half field of 33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.773 | 1.2 | 1.545 / 56 | element 1, asphere |
| 2 | 2.039 | 4.416 | air | asphere |
| 3 | -1.964 | 0.8 | 1.66 / 20.4 | element 2, asphere |
| 4 | -3.432 | 0.286 | air | asphere |
| 5 | infinity | -0.216 | air | stop |
| 6 | 8.703 | 2.019 | 1.544 / 56 | element 3, asphere |
| 7 | -11.686 | 0.1 | air | asphere |
| 8 | 5.823 | 2.5 | 1.639 / 23.5 | element 4, asphere |
| 9 | 10.042 | 0.1 | air | asphere |
| 10 | 4.771 | 4.115 | 1.534 / 55.9 | element 5, asphere |
| 11 | -2.183 | 0.018 | 1.485 / 53.2 | element 6, asphere |
| 12 | -2.518 | 1.562 | 1.66 / 20.4 | element 7, asphere |
| 13 | -14.626 | 2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.104 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.38213 | -2.8755E-03 | -1.3345E-04 | 7.9928E-06 | -1.7316E-07 |
| 2 | -0.62959 | -3.2687E-03 | -4.735E-04 | 1.3437E-05 | -1.0728E-06 |
| 3 | -2.8071 | -5.8301E-03 | -2.0124E-06 | 5.3504E-05 | -8.9721E-06 |
| 4 | -3.5003 | 2.6734E-03 | -8.082E-05 | 5.3812E-05 | -5.5172E-06 |
| 6 | -46.289 | -2.0118E-03 | 8.7576E-04 | -6.4928E-05 | 2.0325E-06 |
| 7 | 9.6458 | -6.1875E-03 | 8.4041E-04 | -4.9195E-05 | 2.4033E-06 |
| 8 | 0.5844 | -2.5897E-03 | 1.7851E-04 | -1.8548E-05 | 3.1394E-07 |
| 9 | -7.9696 | -3.5471E-03 | 1.3412E-04 | -3.0132E-05 | 1.5463E-06 |
| 10 | -5.9038 | -2.2266E-03 | 2.543E-04 | -3.5209E-05 | 1.0918E-06 |
| 11 | -0.84528 | -1.139E-03 | 1.7401E-03 | -3.3578E-04 | 2.3127E-05 |
| 12 | -1.1322 | -1.0137E-02 | 5.7316E-04 | -4.2709E-06 | 4.5815E-06 |
| 13 | -82.518 | -1.5728E-03 | 5.7022E-04 | -3.5438E-05 | 2.4842E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.78 | mm | 0.0862 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.89 | mm | 0.0711 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.5 | mm | 0.076 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.63 | mm | 0.141 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.53 | mm | 0.0282 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
