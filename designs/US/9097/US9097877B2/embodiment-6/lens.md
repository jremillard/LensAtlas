# Miniature camera lens, 5 elements, 2.67 mm, f/2.45

- lens: US9097877B2/embodiment-6
- source: US9097877B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.67
- f_number: 2.45
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 5 elements and 10 aspheric surfaces. The focal length is 2.67 mm at
f/2.45, with a half field of 42.8 degrees.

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
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.022 | air | stop |
| 2 | 2.665 | 0.381 | 1.544 / 55.9 | element 1, asphere |
| 3 | -67.371 | 0.191 | air | asphere |
| 4 | 3.189 | 0.394 | 1.544 / 55.9 | element 2, asphere |
| 5 | -21.35 | 0.168 | air | asphere |
| 6 | -1.103 | 0.59 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.855 | 0.035 | air | asphere |
| 8 | -2.03 | 0.3 | 1.634 / 23.8 | element 4, asphere |
| 9 | 7.595 | 0.05 | air | asphere |
| 10 | 1.093 | 0.7 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.296 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.6094 | -5.7199E-02 | -2.0058E-01 | -5.6842E-02 | -5.7656E-01 | 2.617E+00 | -4.5231E+00 | -3.063E+00 |
| 3 | 1 | -3.2711E-01 | -1.1271E-01 | -4.7366E-01 | 1.8826E+00 | -3.8974E+00 | 2.6993E+00 | 1.8005E+00 |
| 4 | 1.7045 | -2.3006E-01 | -4.7523E-01 | 2.7181E-02 | -6.1544E-01 | 1.2508E+00 | -2.0966E+00 | 2.6321E+00 |
| 5 | -50 | 6.7552E-02 | -4.5521E-01 | -6.2381E-02 | 5.7022E-02 | 1.0799E-01 | -1.0177E-01 | -4.8071E-03 |
| 6 | -3.619 | 5.5401E-02 | -6.0861E-02 | -1.5905E-01 | 1.4997E-01 | 9.7723E-02 | 4.4465E-02 | -9.2247E-02 |
| 7 | -0.65578 | -1.6603E-01 | 1.4735E-01 | 1.813E-02 | 9.4403E-03 | 7.574E-04 | -8.1571E-04 | 4.3084E-02 |
| 8 | -1 | -4.6917E-01 | -6.8452E-02 | 1.6297E-01 | 8.7198E-02 | 3.0288E-03 | -2.122E-02 | -6.715E-03 |
| 9 | -50 | -4.3032E-01 | 1.8765E-01 | -6.7613E-04 | 1.416E-02 | 1.849E-04 | -6.7951E-03 | 1.3202E-03 |
| 10 | -6.4816 | -1.5128E-02 | -1.4621E-01 | 1.1819E-01 | -3.9362E-02 | 4.3985E-03 | 0 | 0 |
| 11 | -1.2977 | -1.4842E-01 | 2.7402E-02 | 2.41E-04 | -1.1328E-03 | 1.1229E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.67 | mm | 0.0107 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.72 | mm | 0.0378 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.13 | mm | 0.041 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.27 | mm | 0.0422 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
