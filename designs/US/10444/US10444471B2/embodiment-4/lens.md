# Wide-angle lens, 7 elements, 2.85 mm, f/1.7

- lens: US10444471B2/embodiment-4
- source: US10444471B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 1.7
- half_field_deg: 45.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 2.85 mm at f/1.7, with a half field of 45.8 degrees.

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
- Half field: 45.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.871 | 0.156 | 1.669 / 19.5 | element 1, asphere |
| 2 | -6.558 | 0.01 | air | asphere |
| 3 | 5.328 | 0.222 | 1.582 / 30.2 | element 2, asphere |
| 4 | 2.5 | 0.084 | air | asphere |
| 5 | infinity | 0.073 | air | stop |
| 6 | 2.435 | 0.71 | 1.544 / 56 | element 3, asphere |
| 7 | -2.129 | 0.061 | air | asphere |
| 8 | -202.84 | 0.265 | 1.614 / 26 | element 4, asphere |
| 9 | 2.367 | 0.443 | air | asphere |
| 10 | -10.852 | 0.271 | 1.669 / 19.5 | element 5, asphere |
| 11 | 17.484 | 0.082 | air | asphere |
| 12 | -5.477 | 0.82 | 1.544 / 56 | element 6, asphere |
| 13 | -0.718 | 0.01 | air | asphere |
| 14 | 2.374 | 0.521 | 1.582 / 30.2 | element 7, asphere |
| 15 | 0.658 | 0.9 | air | asphere |
| 16 | infinity | 0.145 | 1.517 / 64.2 |  |
| 17 | infinity | 0.168 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -90 | 3.9292E-03 | -1.0175E-02 | -1.454E-02 | 4.541E-03 | 0 | 0 |
| 2 | -90 | 4.852E-02 | 5.6861E-02 | -1.7879E-01 | 9.3495E-02 | 0 | 0 |
| 3 | -39.806 | -1.4567E-01 | 3.7878E-01 | -5.9018E-01 | 3.0204E-01 | 0 | 0 |
| 4 | -10.643 | -3.3453E-01 | 3.9033E-01 | -4.5607E-01 | 2.4837E-01 | 0 | 0 |
| 6 | -9.4487 | -5.196E-02 | -7.3333E-02 | 2.2118E-02 | -6.8945E-03 | 0 | 0 |
| 7 | -6.3529 | -2.6692E-02 | -2.2919E-01 | 2.2493E-01 | -9.5372E-02 | 0 | 0 |
| 8 | 90 | -1.201E-01 | -2.0549E-01 | 3.5342E-01 | -2.1489E-01 | 4.4415E-02 | 0 |
| 9 | 0.53244 | -1.7546E-01 | 5.1545E-02 | 9.6736E-03 | -3.5847E-02 | 8.4658E-03 | 0 |
| 10 | 38.252 | -9.9707E-02 | 1.1923E-01 | -2.8298E-01 | 1.8309E-01 | -3.5912E-02 | 0 |
| 11 | -88.565 | -2.6103E-01 | 3.2334E-01 | -3.2475E-01 | 1.7025E-01 | -4.1801E-02 | 4.0807E-03 |
| 12 | 6.7662 | -2.4494E-01 | 2.6783E-01 | -7.2814E-02 | -1.3804E-02 | 1.256E-02 | -2.2052E-03 |
| 13 | -4.1134 | -3.0251E-01 | 3.7173E-01 | -3.6724E-01 | 2.327E-01 | -6.8859E-02 | 7.4307E-03 |
| 14 | -0.86798 | -8.9492E-02 | 2.3744E-02 | -7.9564E-03 | 1.9556E-03 | -2.3098E-04 | 9.7659E-06 |
| 15 | -4.3363 | -2.3257E-02 | 5.476E-04 | 1.0468E-03 | -3.401E-04 | 4.4025E-05 | -2.1078E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.05 | mm | 0.0964 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.33 | mm | 0.0666 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.81 | mm | 0.0305 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.97 | mm | 0.0798 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.43 | mm | 0.0114 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.76 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
