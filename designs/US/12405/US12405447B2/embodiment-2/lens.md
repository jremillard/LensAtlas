# Wide-angle lens, 7 elements, 2.35 mm, f/2.09

- lens: US12405447B2/embodiment-2
- source: US12405447B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.35
- f_number: 2.09
- half_field_deg: 85.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 7 elements and 8 aspheric surfaces. The focal length
is 2.35 mm at f/2.09, with a half field of 85.1 degrees.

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
- Half field: 85.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.6707 | 0.8 | 1.734 / 51.5 | element 1 |
| 2 | 2.3978 | 2.474 | air |  |
| 3 | -3.0758 | 0.772 | 1.544 / 56 | element 2, asphere |
| 4 | -5.3654 | 0.972 | air | asphere |
| 5 | infinity | 0.251 | air | stop |
| 6 | -11.0613 | 0.907 | 1.589 / 61.1 | element 3, asphere |
| 7 | -3.2426 | 0.206 | air | asphere |
| 8 | 19.9233 | 1.085 | 1.534 / 55.9 | element 4, asphere |
| 9 | -6.4966 | -0.002 | air | asphere |
| 10 | infinity | 0.462 | air |  |
| 11 | 5.8727 | 1.913 | 1.734 / 51.5 | element 5 |
| 12 | -5.3 | 0.155 | air |  |
| 13 | -4.2838 | 0.6 | 1.946 / 17.9 | element 6 |
| 14 | 9.5573 | 0.211 | air |  |
| 15 | 8.6003 | 0.709 | 1.566 / 37.4 | element 7, asphere |
| 16 | -14.7405 | 1.5 | air | asphere |
| 17 | infinity | 0.7 | 1.516 / 64.1 |  |
| 18 | infinity | 0.674 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.98516 | 2.8003133E-02 | -3.3187805E-03 | 1.6706247E-04 | 2.4834684E-05 | -1.0209787E-05 | 1.6267085E-06 | -8.4461354E-08 |
| 4 | -28.6221 | 2.3735648E-02 | 6.4808806E-03 | -6.9635522E-04 | -1.9996789E-03 | 2.2454618E-03 | -9.0578952E-04 | 1.4126124E-04 |
| 6 | 36.3892 | 5.0994703E-03 | -4.736449E-03 | -3.4561713E-04 | 7.5121807E-04 | -4.3836732E-04 | 1.1729417E-04 | 0 |
| 7 | 0.590375 | 2.1529646E-02 | -2.5146249E-02 | 1.2295665E-02 | -4.0875603E-03 | 7.529542E-04 | -5.306077E-05 | 0 |
| 8 | -51.3379 | 3.1424391E-02 | -2.704427E-02 | 1.4934377E-02 | -5.8598868E-03 | 1.5945517E-03 | -2.7932539E-04 | 2.8456772E-05 |
| 9 | 7.35385 | 8.430964E-03 | -9.5608481E-04 | -1.973579E-04 | 1.5016713E-04 | -4.1906366E-05 | 1.055105E-05 | -1.7392832E-06 |
| 15 | 11.5161 | -3.2613893E-03 | -2.3990333E-03 | 1.1436581E-03 | -3.7617455E-04 | -3.1056497E-05 | 5.1421583E-05 | -1.4130623E-05 |
| 16 | -87.576 | 4.739483E-03 | -1.968757E-03 | 1.5209583E-03 | -5.5837269E-04 | 6.6293979E-05 | 1.2263807E-05 | -4.7547745E-06 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.3013201E-06 | 0 |
| 9 | 1.5958555E-07 | 0 |
| 15 | 1.7281752E-06 | -8.4047867E-08 |
| 16 | 5.5775748E-07 | -2.3693743E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.56 | mm | 0.0365 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.03 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.47 | mm | 0.0598 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.31 | mm | 0.0745 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.06 | mm | 0.0245 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9.7 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
