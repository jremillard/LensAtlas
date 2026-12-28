# Miniature camera lens, 6 elements, 7.28 mm, f/2.28

- lens: US10627603B2/embodiment-4
- source: US10627603B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.28
- f_number: 2.28
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 7.28 mm at f/2.28, with a half field of 21.6 degrees.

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
- Half field: 21.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.151 | 0.701 | 1.544 / 55.9 | element 1, asphere |
| 2 | 6.147 | 0.314 | air | asphere |
| 3 | 12.507 | 0.46 | 1.544 / 55.9 | element 2, asphere |
| 4 | -7.186 | -0.116 | air | asphere |
| 5 | infinity | 0.228 | air | stop |
| 6 | 5.314 | 0.243 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.408 | 1.989 | air | asphere |
| 8 | 15.375 | 0.487 | 1.634 / 23.8 | element 4, asphere |
| 9 | 11.555 | 0.461 | air | asphere |
| 10 | -10.045 | 0.23 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.189 | 0.266 | air | asphere |
| 12 | 5.272 | 0.734 | 1.669 / 19.5 | element 6, asphere |
| 13 | 7.083 | 0.35 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.17189 | -3.9649E-03 | 5.0297E-04 | -4.1386E-05 | -1.0982E-04 | 7.8388E-06 | 0 | 0 |
| 2 | -14.522 | -1.3616E-04 | 8.3312E-03 | -1.5784E-03 | -1.749E-05 | 7.8784E-06 | 0 | 0 |
| 3 | 42.331 | 2.387E-04 | 1.6242E-02 | -8.6983E-03 | 2.2268E-03 | -4.5114E-04 | -6.6587E-05 | 0 |
| 4 | -16.19 | 1.6275E-02 | -7.098E-03 | 2.2607E-03 | -1.3986E-03 | 8.8067E-05 | -7E-06 | 0 |
| 6 | -90 | 1.2971E-03 | -5.543E-02 | 9.1328E-02 | -6.3676E-02 | 2.2924E-02 | -3.2797E-03 | 0 |
| 7 | -1.9892 | -6.6618E-02 | 3.9864E-02 | 1.9112E-02 | -2.1009E-02 | 7.3452E-03 | 0 | 0 |
| 8 | 90 | -6.3586E-02 | -2.6417E-02 | 1.1011E-02 | -8.1911E-03 | 1.9738E-03 | 0 | 0 |
| 9 | -90 | -7.1644E-02 | 2.7155E-02 | -5.4729E-02 | 3.8779E-02 | -1.3038E-02 | 2.0304E-03 | -1.0724E-04 |
| 10 | 26.224 | -1.5979E-01 | 5.4826E-02 | 9.9666E-03 | -2.4199E-02 | 1.4957E-02 | -4.3325E-03 | 4.6926E-04 |
| 11 | -10.085 | -1.1501E-01 | 4.7571E-02 | -6.475E-03 | -1.815E-03 | 8.473E-04 | -1.3256E-04 | 7.8561E-06 |
| 12 | 2.1165 | -1.0922E-01 | 9.126E-02 | -5.0998E-02 | 1.5153E-02 | -2.4171E-03 | 1.9905E-04 | -6.7076E-06 |
| 13 | -14.961 | -1.8741E-01 | 1.3711E-01 | -5.6956E-02 | 1.2836E-02 | -1.5618E-03 | 9.7623E-05 | -2.4935E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.28 | mm | 0.0291 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.73 | mm | 0.0458 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.46 | mm | 0.0677 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.81 | mm | 0.0545 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -77.18 | mm | 0.617 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 26.53 | mm | 0.212 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
