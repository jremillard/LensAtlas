# Wide-angle lens, 6 elements, 3.328 mm, f/2.28

- lens: US10054791B2/example-6
- source: US10054791B2
- example: Example 6, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.328
- f_number: 2.28
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 8 aspheric surfaces. The focal length is 3.328 mm at f/2.28, with a half field of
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
| 1 | 46.3777 | 1.01 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 3.3214 | 2.447 | air | asphere |
| 3 | -14.6002 | 1.9 | 1.8061 / 40.93 | element 2, asphere |
| 4 | -9.79 | 1.59 | air | asphere |
| 5 | infinity | 0.25 | air | stop |
| 6 | 10.6791 | 0.8 | 1.92286 / 18.9 | element 3 |
| 7 | 7.459 | 2.318 | air |  |
| 8 | 8.5434 | 2.412 | 1.6516 / 58.55 | element 4, asphere |
| 9 | -6.9284 | 0.155 | air | asphere |
| 10 | 6.7792 | 3.453 | 1.497 / 81.54 | element 5, asphere |
| 11 | -5.3799 | 0.572 | air | asphere |
| 12 | -4.224 | 0.8 | 1.92286 / 18.9 | element 6 |
| 13 | -20.4123 | 3.1282 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0388813 | -5.8026923E-05 | 1.6829806E-06 | 1.124745E-07 | 1.8703198E-10 | -3.8167564E-11 | -2.2944987E-12 |
| 2 | -0.01972084 | -2.8184824E-04 | 2.1929698E-05 | -2.8553381E-06 | -1.0399483E-06 | -2.4352323E-08 | 1.3279288E-08 |
| 3 | 3.9920557 | -2.4637941E-05 | -1.4719627E-04 | 3.3460159E-05 | -2.5241465E-06 | -7.1887757E-08 | 2.3973346E-08 |
| 4 | -3.9130832 | -1.3499903E-04 | 3.5082499E-05 | 7.4142118E-06 | -2.4316303E-06 | 2.3743904E-07 | 2.101675E-08 |
| 8 | -3.4001174 | 3.4410756E-04 | -9.7140471E-05 | -3.0047668E-06 | -1.9130765E-06 | 3.5028996E-07 | -6.0558079E-08 |
| 9 | -1.066650853 | -1.0417861E-04 | -5.3433764E-05 | 1.1527252E-07 | -7.9849999E-07 | 6.3559364E-09 | -6.9329469E-09 |
| 10 | -0.58885217 | -4.2394618E-05 | -4.4436767E-06 | 8.0670541E-07 | 1.282415E-08 | 5.0995653E-10 | -5.2398882E-09 |
| 11 | -0.03189745 | 1.7903684E-05 | 1.3280146E-05 | 6.5988611E-07 | -4.0629926E-08 | 8.3273147E-09 | -6.6713943E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3278 | mm | 0.0133 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 3.13 | mm | 0.0125 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
