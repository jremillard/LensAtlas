# Wide-angle lens, 8 elements, 2.33 mm, f/1.93

- lens: US12405447B2/embodiment-7
- source: US12405447B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.33
- f_number: 1.93
- half_field_deg: 85.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length
is 2.33 mm at f/1.93, with a half field of 85.1 degrees.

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
| 1 | 12.515 | 0.8 | 1.734 / 51.5 | element 1 |
| 2 | 3.3608 | 3.759 | air |  |
| 3 | -4.3171 | 1.466 | 1.544 / 56 | element 2, asphere |
| 4 | -12.6758 | 1.861 | air | asphere |
| 5 | infinity | 0.056 | air | stop |
| 6 | 13.3969 | 1.021 | 1.589 / 61.1 | element 3 |
| 7 | -7.3443 | 0.615 | air |  |
| 8 | 14.3929 | 1.076 | 1.534 / 56 | element 4, asphere |
| 9 | -7.5051 | 0.119 | air | asphere |
| 10 | infinity | -0.019 | air |  |
| 11 | 5.3638 | 1.762 | 1.734 / 51.5 | element 5 |
| 12 | -5.7679 | 0.005 | 1.55 / 43.9 | element 6 |
| 13 | -5.7679 | 0.6 | 1.922 / 20.9 | element 7 |
| 14 | 27.6149 | 0.487 | air |  |
| 15 | -28.9213 | 0.36 | 1.686 / 18.4 | element 8, asphere |
| 16 | 14.9801 | 1.5 | air | asphere |
| 17 | infinity | 0.7 | 1.516 / 64.1 |  |
| 18 | infinity | 0.827 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.111332 | 1.3541242E-02 | -6.0590696E-04 | -7.2486615E-05 | 2.4948929E-05 | -3.2565941E-06 | 1.9449177E-07 | -3.7074481E-09 |
| 4 | 33.0833 | 2.0516852E-02 | 2.1415822E-04 | 4.0121107E-04 | -4.1541338E-04 | 2.2184576E-04 | -5.1448809E-05 | 4.6529513E-06 |
| 8 | -53.7767 | 7.1703393E-03 | 9.8658087E-04 | -1.1835713E-03 | 8.9950164E-04 | -4.1071311E-04 | 1.0958956E-04 | -1.5817503E-05 |
| 9 | 9.02818 | 4.3252912E-03 | 9.5882626E-04 | -3.606242E-04 | 3.153365E-04 | -1.5538857E-04 | 4.4700011E-05 | -6.8289556E-06 |
| 15 | 90 | -1.9221546E-02 | 7.6570636E-03 | -7.0815953E-03 | 4.623931E-03 | -1.9883666E-03 | 5.2678944E-04 | -8.2501482E-05 |
| 16 | 0.703796 | -8.6415383E-03 | 6.7284781E-03 | -5.2350346E-03 | 3.2743737E-03 | -1.3748873E-03 | 3.6496647E-04 | -5.9218245E-05 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 8 | 9.4940735E-07 | 0 |
| 9 | 4.3323005E-07 | 0 |
| 15 | 6.8085197E-06 | -2.1994732E-07 |
| 16 | 5.3704376E-06 | -2.0871695E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.33 | mm | 0.00932 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.83 | mm | 0.103 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.2 | mm | 0.0656 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.39 | mm | 0.0751 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.06 | mm | 0.0325 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.13 | mm | 0.041 | printed | TABLE-US-00018 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -14.34 | mm | 0.115 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
