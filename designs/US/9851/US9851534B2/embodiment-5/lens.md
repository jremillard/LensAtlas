# Wide-angle lens, 5 elements, 2.235 mm, f/2.2

- lens: US9851534B2/embodiment-5
- source: US9851534B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.235
- f_number: 2.2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.235 mm at
f/2.2, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.021575 | air | stop |
| 2 | 2.77865 | 0.428111 | 1.565 / 58 | element 1, asphere |
| 3 | -3.13322 | 0.266153 | air | asphere |
| 4 | -0.62603 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -0.71438 | 0.05 | air | asphere |
| 6 | 1.22315 | 0.222233 | 1.565 / 58 | element 3, asphere |
| 7 | 1.31193 | 0.345874 | air | asphere |
| 8 | -2.00887 | 0.539374 | 1.565 / 58 | element 4, asphere |
| 9 | -0.73957 | 0.376755 | air | asphere |
| 10 | -1.00738 | 0.221743 | 1.65 / 21.4 | element 5, asphere |
| 11 | -20 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.399757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.99142 | -1.6669E-01 | 1.02722E-01 | -3.3431E+00 | 6.65787E+00 | 5.74827E+00 | -4.22341E+01 |
| 3 | -4.24192 | -4.47564E-01 | -4.69434E-01 | 1.21399E+00 | -5.97802E+00 | 1.50111E+01 | -1.74337E+01 |
| 4 | -0.888444 | 5.13471E-02 | 1.64426E+00 | -4.428E+00 | 1.26191E+01 | -3.05813E+01 | 2.70921E+01 |
| 5 | -0.984164 | 8.21572E-02 | 1.45754E+00 | -4.89701E-01 | -4.53862E+00 | 5.08335E+00 | -1.27778E+00 |
| 6 | -15.787249 | 1.26874E-01 | -3.28325E-01 | 2.47475E-01 | 1.30786E-01 | -6.0237E-01 | 3.48094E-01 |
| 7 | -12.912034 | -1.06416E-01 | 9.17856E-02 | -1.19557E-01 | 1.48308E-01 | -2.17718E-01 | 1.07526E-01 |
| 8 | 1.133182 | -1.77492E-01 | 2.79443E-01 | 1.25483E-01 | -5.83854E-02 | -9.92883E-02 | 4.95034E-02 |
| 9 | -1.55392 | -1.3211E-01 | 1.05931E-01 | 6.32175E-02 | 9.93323E-03 | 2.62301E-02 | -1.99292E-02 |
| 10 | -0.427047 | 3.98307E-01 | -1.48294E-01 | -5.64466E-02 | 1.96098E-03 | 7.21207E-03 | 1.28124E-02 |
| 11 | -0.129932 | 7.9149E-02 | -7.67527E-02 | 8.38386E-04 | 4.65567E-03 | 1.1889E-03 | -4.9227E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.23522 | mm | 0.00894 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66817 | mm | 0.0213 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -74.452 | mm | 0.596 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.7359 | mm | 0.134 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.62598 | mm | 0.013 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -71.9543): nearly powerless meniscus, very sensitive
  to the index; an index at the 555 nm reference wavelength gives the printed value.
- **Doubtful value** `f_element5` (calculated -1.63956): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
