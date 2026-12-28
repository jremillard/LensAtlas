# Miniature camera lens, 4 elements, 9.64 mm, f/2.95

- lens: US10139594B2/embodiment-2
- source: US10139594B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.64
- f_number: 2.95
- half_field_deg: 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 9.64 mm at f/2.95, with a half field of 16.2 degrees.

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
- Half field: 16.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.619 | air | stop |
| 2 | 2.384 | 0.911 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.16 | 0.253 | air | asphere |
| 4 | -32.282 | 1.988 | 1.66 / 20.4 | element 2, asphere |
| 5 | 7.711 | 0.293 | air | asphere |
| 6 | infinity | 0.47 | air |  |
| 7 | 11.656 | 0.86 | 1.66 / 20.4 | element 3, asphere |
| 8 | 15.098 | 0.239 | air | asphere |
| 9 | -2.506 | 0.43 | 1.544 / 55.9 | element 4, asphere |
| 10 | -3.266 | 1.489 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 2.285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.033861 | -7.0597E-04 | 2.2146E-03 | -7.58E-03 | 7.9679E-03 | -4.1037E-03 | 1.0135E-03 | -1.0083E-04 |
| 3 | 29.059 | 3.5811E-03 | -1.3424E-02 | 1.4773E-02 | -7.4323E-03 | 1.6127E-03 | -1.2852E-04 | 0 |
| 4 | -89.542 | 2.4234E-03 | 5.5133E-04 | 1.4188E-03 | -1.4242E-04 | -2.6719E-04 | 7.5007E-05 | 0 |
| 5 | -10.587 | 2.2458E-03 | 5.6958E-03 | 1.2075E-03 | -7.4678E-04 | 7.351E-04 | 0 | 0 |
| 7 | -73.43 | -5.3695E-02 | -2.8868E-03 | -7.1278E-03 | 2.5735E-03 | -6.2017E-04 | 1.8422E-04 | 0 |
| 8 | 68.441 | -6.3598E-02 | 1.6849E-02 | -6.1093E-03 | 1.183E-03 | -1.1289E-04 | 3.7518E-06 | 0 |
| 9 | -0.57705 | -1.119E-02 | 5.8669E-02 | -2.3853E-02 | 3.9414E-03 | -6.9098E-05 | -5.2175E-05 | 4.2396E-06 |
| 10 | -0.15298 | 4.889E-03 | 3.4486E-02 | -1.9E-02 | 6.1914E-03 | -1.3064E-03 | 1.5715E-04 | -7.9016E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.64 | mm | 0.0386 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.25 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 70.47 | mm | 0.564 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -24.75 | mm | 0.198 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
