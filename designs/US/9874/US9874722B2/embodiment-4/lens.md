# Wide-angle lens, 5 elements, 3.11 mm, f/1.8

- lens: US9874722B2/embodiment-4
- source: US9874722B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.11 mm at f/1.8,
with a half field of 50 degrees.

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
- Half field: 50.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.22952 | air | stop |
| 2 | 1.85543 | 0.323351 | 1.565 / 58 | element 1, asphere |
| 3 | 4.02259 | 0.451954 | air | asphere |
| 4 | 13.22816 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.76987 | 0.063866 | air | asphere |
| 6 | 14.30372 | 0.813297 | 1.565 / 58 | element 3, asphere |
| 7 | -7.51537 | 0.440432 | air | asphere |
| 8 | 3.9112 | 0.664104 | 1.583 / 30.2 | element 4, asphere |
| 9 | -1.78697 | 0.423446 | air | asphere |
| 10 | -1.69555 | 0.384614 | 1.632 / 23.4 | element 5, asphere |
| 11 | 3.94917 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.329249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.81056 | -8.08919E-03 | 6.16441E-02 | -1.34347E-01 | 1.66548E-01 | -1.00744E-01 | 2.28465E-02 |
| 3 | 6.920254 | 1.66907E-02 | -7.37384E-02 | 1.5504E-01 | -1.63622E-01 | 5.75888E-02 | -1.16382E-02 |
| 4 | -50 | -9.41408E-02 | -9.33631E-02 | 6.32463E-02 | 4.55174E-04 | -9.90199E-02 | 2.19684E-02 |
| 5 | 22.219487 | -6.59309E-02 | -1.18278E-01 | 1.62882E-01 | -1.23873E-01 | 5.03186E-02 | -8.64796E-03 |
| 6 | 50 | -2.45875E-02 | -3.6365E-02 | 3.45634E-02 | 2.49263E-03 | -9.62709E-03 | 2.47321E-03 |
| 7 | 13.90358 | -7.68123E-02 | -1.25192E-02 | 1.82598E-02 | -1.46102E-02 | 3.06895E-03 | 3.15123E-04 |
| 8 | 2.080982 | -7.53626E-02 | 2.26118E-02 | -1.5943E-02 | 4.95408E-03 | -1.65361E-03 | 1.12446E-04 |
| 9 | -1.563385 | 2.96645E-02 | -2.49354E-02 | 1.78544E-02 | -7.9335E-03 | 1.30293E-03 | -2.73636E-05 |
| 10 | -0.358726 | 1.23832E-02 | -1.92842E-03 | -1.12204E-02 | 1.20226E-02 | -3.72413E-03 | 3.87876E-04 |
| 11 | -23.55212 | 2.55146E-03 | -1.3485E-02 | 4.86038E-03 | -8.55387E-04 | 7.21051E-05 | -2.40558E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.10964 | mm | 0.0124 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.76521 | mm | 0.0461 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.7807 | mm | 0.126 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.81139 | mm | 0.0705 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.18556 | mm | 0.0175 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.81457 | mm | 0.0145 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -15.912): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value (~0.8% off).
