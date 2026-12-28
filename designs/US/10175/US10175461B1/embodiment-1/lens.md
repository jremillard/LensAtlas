# Wide-angle lens, 6 elements, 1.902 mm, f/2.2

- lens: US10175461B1/embodiment-1
- source: US10175461B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.902
- f_number: 2.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens system with
a wide field of view". It has 6 elements and 12 aspheric surfaces. The focal length is 1.902 mm at
f/2.2, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.707 | 0.298 | 1.544 / 56 | element 1, asphere |
| 3 | 1.027 | 0.514 | air | asphere |
| 4 | -8.964 | 0.262 | 1.65 / 21.4 | element 2, asphere |
| 5 | -7.288 | 0.109 | air | asphere |
| 6 | infinity | -0.019 | air | stop |
| 7 | 2.755 | 0.595 | 1.544 / 56 | element 3, asphere |
| 8 | -1.025 | 0.028 | air | asphere |
| 9 | 2.805 | 0.243 | 1.65 / 21.4 | element 4, asphere |
| 10 | 1.135 | 0.136 | air | asphere |
| 11 | 8.006 | 0.877 | 1.544 / 56 | element 5, asphere |
| 12 | -1.289 | 0.721 | air | asphere |
| 13 | -5.062 | 0.308 | 1.65 / 21.4 | element 6, asphere |
| 14 | 1.582 | 0.264 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 2.5708 | 1.4115E-02 | 1.0027E-01 | -1.729E-01 | 1.4304E-01 | -6.1235E-02 | 1.0963E-02 |
| 3 | -0.36591 | 1.7208E-01 | 3.8341E-01 | 1.579E-01 | 9.2949E-01 | -3.9031E+00 | 7.1675E+00 |
| 4 | 141.28 | -2.2807E-01 | 5.679E-03 | -5.4852E-01 | 2.2361E+00 | -2.8883E+00 | 2.6282E+00 |
| 5 | 91.079 | -2.0772E-01 | -2.1946E-01 | 5.0992E-02 | 1.1123E+01 | -4.0827E+01 | 5.2772E+01 |
| 7 | -1.9131 | -2.348E-02 | -5.3288E-01 | 2.7965E+00 | -1.0727E+01 | 2.3166E+01 | -1.8168E+01 |
| 8 | -2.6566 | -6.943E-03 | -1.4222E+00 | 4.8118E+00 | -1.0506E+01 | 1.1634E+01 | -3.9539E+00 |
| 9 | 8.8458 | -4.4931E-01 | -5.2471E-01 | 2.7367E+00 | -7.5253E+00 | 1.0598E+01 | -5.6839E+00 |
| 10 | -7.7049 | -6.2864E-02 | -7.9497E-02 | 2.8358E-01 | -3.8051E-01 | 3.1313E-01 | -1.2103E-01 |
| 11 | -1.1811 | 6.754E-03 | 6.9941E-02 | -7.0811E-02 | 5.993E-02 | -1.7155E-02 | -1.369E-03 |
| 12 | -0.89914 | 3.1845E-02 | -7.1807E-02 | 1.2517E-01 | -1.6161E-01 | 9.904E-02 | -1.116E-03 |
| 13 | 12.07 | -4.2305E-01 | 4.1613E-01 | -2.6934E-01 | 2.373E-02 | 2.2149E-02 | 0 |
| 14 | -17.129 | -1.8983E-01 | 1.4482E-01 | -7.6514E-02 | 1.827E-02 | -1.59E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.902 | mm | 0.00761 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 56 | mm | 0.448 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.08 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated 56.4897), `f_element4` (calculated -3.11125):
  low-Abbe element prints about 1% shorter focal length than the d-line index gives, V=56 elements
  match; consistent with computation near 546-555 nm (no wavelength stated).
