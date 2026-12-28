# Wide-angle lens, 6 elements, 3.33 mm, f/2.28

- lens: US10054791B2/example-9
- source: US10054791B2
- example: Example 9, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.28
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 8 aspheric surfaces. The focal length is 3.33 mm at f/2.28, with a half field of
61.5 degrees.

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
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.3736 | 1.01 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 3.3285 | 2.445 | air | asphere |
| 3 | -14.597 | 1.932 | 1.8061 / 40.93 | element 2, asphere |
| 4 | -9.9257 | 1.59 | air | asphere |
| 5 | infinity | 0.25 | air | stop |
| 6 | 9.4702 | 0.8 | 1.92286 / 18.9 | element 3 |
| 7 | 7.1652 | 2.165 | air |  |
| 8 | 8.8618 | 2.385 | 1.603 / 65.44 | element 4, asphere |
| 9 | -6.9866 | 0.155 | air | asphere |
| 10 | 7.0553 | 3.556 | 1.58913 / 61.13 | element 5, asphere |
| 11 | -5.4694 | 0.529 | air | asphere |
| 12 | -4.2952 | 0.8 | 1.92286 / 18.9 | element 6 |
| 13 | -25.5142 | 3.2368 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0334431 | -5.8024774E-05 | 1.6955864E-06 | 1.043149E-07 | 2.5067838E-10 | -3.8448124E-11 | -2.2859516E-12 |
| 2 | -0.01969923 | -2.8189727E-04 | 2.1923972E-05 | -2.7590165E-06 | -1.053054E-06 | -2.4352323E-08 | 1.2838233E-08 |
| 3 | 3.9803975 | -2.4592151E-05 | -1.4721083E-04 | 3.345736E-05 | -2.52162E-06 | -4.7567233E-08 | 2.0615387E-08 |
| 4 | -3.9122859 | -1.354115E-04 | 3.5104654E-05 | 7.3374649E-06 | -2.1893681E-06 | 1.9800451E-07 | 2.1789265E-08 |
| 8 | -3.3566731 | 3.4500517E-04 | -9.7141907E-05 | -2.5227471E-06 | -1.5434752E-06 | 1.2915844E-08 | -1.6042183E-08 |
| 9 | -1.066641328 | -1.0417181E-04 | -5.3439221E-05 | 1.1083583E-07 | -8.0806789E-07 | 1.5164494E-09 | -1.053533E-09 |
| 10 | -0.58945892 | -4.2399135E-05 | -4.4417478E-06 | 7.917889E-07 | 2.0223586E-08 | 2.4212796E-08 | -5.6950966E-09 |
| 11 | -0.03124535 | 1.7945446E-05 | 1.3280435E-05 | 6.4981907E-07 | -4.0474813E-08 | 5.900376E-09 | -5.4939693E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3298 | mm | 0.0133 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 3.24 | mm | 0.013 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
