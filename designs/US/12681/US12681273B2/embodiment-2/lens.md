# Wide-angle lens, 8 elements, 2.74 mm, f/2.25

- lens: US12681273B2/embodiment-2
- source: US12681273B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.25
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 12 aspheric surfaces. The focal length
is 2.74 mm at f/2.25, with a half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.7931 | 0.723 | 1.713 / 53.8 | element 1 |
| 2 | 2.2018 | 1.346 | air |  |
| 3 | 12.4591 | 0.51 | 1.671 / 19.5 | element 2, asphere |
| 4 | -21.3134 | 0.16 | air | asphere |
| 5 | infinity | 0.225 | air |  |
| 6 | -3.6351 | 0.961 | 1.587 / 28.3 | element 3, asphere |
| 7 | -5.2904 | 0.787 | air | asphere |
| 8 | infinity | 0.1 | air | stop |
| 9 | -14.71 | 1.321 | 1.743 / 49.2 | element 4, asphere |
| 10 | -3.384 | 0.797 | air | asphere |
| 11 | infinity | 0 | air |  |
| 12 | 5.6926 | 2.096 | 1.545 / 56 | element 5, asphere |
| 13 | -1.7851 | 0.031 | 1.485 / 53.2 | element 6, asphere |
| 14 | -1.8167 | 1.744 | 1.671 / 19.5 | element 7, asphere |
| 15 | -6.2111 | 1.405 | air | asphere |
| 16 | 7.9389 | 0.5 | 1.566 / 37.4 | element 8, asphere |
| 17 | 4.4466 | 0.144 | air | asphere |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 1.097 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 43.4845 | 4.402179E-02 | -7.982766E-03 | 3.916888E-03 | -3.786498E-03 | 2.278699E-03 | -8.368653E-04 | 1.12619E-04 |
| 4 | 90 | 7.254236E-02 | -1.65301E-02 | 1.039855E-02 | -9.490568E-03 | 6.595741E-03 | -2.994799E-03 | 5.405926E-04 |
| 6 | -1.21787 | 5.555651E-02 | -2.756774E-02 | 2.570082E-02 | -1.92222E-02 | 1.049711E-02 | -3.475686E-03 | 5.20212E-04 |
| 7 | -3.86495 | 3.719164E-02 | -9.476634E-03 | 1.264976E-02 | -1.092817E-02 | 6.83543E-03 | -2.439148E-03 | 4.053719E-04 |
| 9 | 85.0189 | 1.214166E-02 | -4.641774E-03 | 8.768388E-04 | -1.7047E-04 | 6.184723E-17 | 0 | 0 |
| 10 | 0.198714 | -6.036195E-04 | -2.190703E-03 | 8.577967E-05 | 1.569983E-05 | -2.349006E-05 | 0 | 0 |
| 12 | -4.53976 | 2.512325E-03 | -1.275622E-03 | 7.708265E-05 | 1.62002E-04 | -9.262891E-05 | 2.523901E-05 | -2.984518E-06 |
| 13 | -0.814165 | 1.336288E-01 | -2.411011E-01 | 2.308995E-01 | -1.252628E-01 | 3.880401E-02 | -6.381877E-03 | 4.319909E-04 |
| 14 | -0.652283 | 6.112604E-02 | -8.338957E-02 | 7.979849E-02 | -4.335554E-02 | 1.342186E-02 | -2.218527E-03 | 1.524794E-04 |
| 15 | -32.5951 | -1.059554E-02 | 5.772006E-03 | -1.716712E-03 | 3.63655E-04 | -5.065448E-05 | 4.044475E-06 | -1.308798E-07 |
| 16 | -90 | -2.076297E-02 | -4.867577E-03 | 3.062882E-03 | -8.325997E-04 | 1.250499E-04 | -9.476551E-06 | 2.777192E-07 |
| 17 | -15.0886 | -2.205278E-02 | 4.611002E-04 | 3.268054E-04 | -1.020184E-04 | 1.174604E-05 | -4.026856E-07 | -7.084553E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.79 | mm | 0.0943 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.2 | mm | 0.202 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.55 | mm | 0.0364 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -18.83 | mm | 0.151 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
