# Miniature camera lens, 5 elements, 8.78 mm, f/2.63

- lens: US10545315B2/embodiment-10
- source: US10545315B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.78
- f_number: 2.63
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.78 mm at f/2.63, with a half field of 15.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.21 | 1.29 | 1.545 / 56 | element 1, asphere |
| 2 | -13.835 | 0.05 | air | asphere |
| 3 | infinity | 0.116 | air | stop |
| 4 | -4.937 | 0.552 | 1.614 / 26 | element 2, asphere |
| 5 | 10.036 | 0.354 | air | asphere |
| 6 | -60.972 | 1.147 | 1.66 / 20.4 | element 3, asphere |
| 7 | -3.943 | 0.273 | air | asphere |
| 8 | -2.475 | 0.35 | 1.65 / 21.5 | element 4, asphere |
| 9 | -4.587 | 0.581 | air | asphere |
| 10 | -2.325 | 0.821 | 1.614 / 26 | element 5, asphere |
| 11 | -4.563 | 1.41 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.13278 | -1.4579E-03 | -1.3302E-04 | 1.6058E-05 | -1.1063E-04 | 7.994E-05 | -2.4617E-05 | 0 |
| 2 | -19.251 | 1.8162E-02 | -1.0955E-02 | 5.5663E-03 | -1.4406E-03 | -1.207E-04 | 1.066E-04 | 0 |
| 4 | 7.4853 | 5.8158E-02 | -2.8813E-02 | 1.6246E-02 | -4.0417E-03 | 2.9266E-05 | 2.2912E-04 | 0 |
| 5 | -29.864 | 4.1913E-02 | -2.527E-02 | 7.9759E-03 | 2.3843E-03 | -2.3645E-03 | 5.6435E-04 | 0 |
| 6 | 99 | -2.89E-02 | -1.4928E-02 | -5.8608E-03 | 6.2617E-03 | -3.0531E-03 | 3.0917E-04 | 0 |
| 7 | -12.068 | -4.2942E-02 | -1.4294E-02 | 1.8803E-02 | -1.1041E-02 | 3.3258E-03 | -3.3392E-04 | 0 |
| 8 | -13.017 | 3.6606E-02 | 5.555E-03 | -5.3289E-02 | 6.2893E-02 | -3.6845E-02 | 1.0934E-02 | -1.2101E-03 |
| 9 | -30.454 | 1.1098E-01 | -5.3459E-03 | -7.0668E-02 | 9.2955E-02 | -5.8182E-02 | 1.8869E-02 | -2.4622E-03 |
| 10 | 0.65875 | 2.0625E-02 | 4.4711E-02 | -1.5333E-01 | 2.1453E-01 | -1.6024E-01 | 6.2521E-02 | -9.9427E-03 |
| 11 | 4.3954 | 1.9551E-03 | 7.3256E-03 | -1.1096E-02 | 5.7783E-03 | -9.9452E-04 | -1.1117E-04 | 3.8822E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.78 | mm | 0.0351 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.6 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.34 | mm | 0.0507 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.84 | mm | 0.0707 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.98 | mm | 0.0718 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
