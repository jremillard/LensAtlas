# Miniature camera lens, 6 elements, 7.48 mm, f/2.25

- lens: US10466444B2/embodiment-3
- source: US10466444B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: 2.25
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 7.48 mm at f/2.25, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.831 | air | stop |
| 2 | 1.992 | 1.188 | 1.545 / 56.1 | element 1, asphere |
| 3 | -9.293 | 0.06 | air | asphere |
| 4 | 13.932 | 0.22 | 1.669 / 19.5 | element 2, asphere |
| 5 | 4.136 | 0.213 | air | asphere |
| 6 | 6.038 | 0.454 | 1.544 / 56 | element 3, asphere |
| 7 | 4.598 | 0.36 | air | asphere |
| 8 | infinity | 0.303 | air |  |
| 9 | 73.402 | 0.25 | 1.584 / 28.2 | element 4, asphere |
| 10 | 2.55 | 1.469 | air | asphere |
| 11 | -3.908 | 0.26 | 1.544 / 56 | element 5, asphere |
| 12 | 12.623 | 0.064 | air | asphere |
| 13 | 35.791 | 0.724 | 1.669 / 19.5 | element 6, asphere |
| 14 | -3.801 | 0.3 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.046241 | -1.2531E-03 | -1.0873E-03 | -9.2024E-05 | -1.567E-04 | 4.2031E-05 | 0 | 0 |
| 3 | -98.744 | -2.2248E-02 | 9.8951E-02 | -7.2261E-02 | 2.4139E-02 | -3.1295E-03 | 0 | 0 |
| 4 | 40.098 | -1.6038E-01 | 3.3775E-01 | -2.3366E-01 | 7.8178E-02 | -1.1032E-02 | 0 | 0 |
| 5 | 1.9383 | -1.9285E-01 | 4.0542E-01 | -2.3655E-01 | 5.852E-02 | -6.4486E-03 | 0 | 0 |
| 6 | 15.357 | -3.8109E-02 | 2.3032E-01 | -1.8763E-01 | 7.3378E-02 | -1.3921E-02 | 0 | 0 |
| 7 | -90.714 | 8.0531E-02 | -8.3367E-02 | 2.6737E-02 | -1.0571E-02 | 2.3386E-03 | 0 | 0 |
| 9 | 90 | -2.264E-01 | -3.9377E-02 | 3.0868E-01 | -5.5767E-01 | 4.7406E-01 | -1.5612E-01 | 0 |
| 10 | 3.0479 | -1.3421E-01 | -4.7079E-02 | 5.2289E-01 | -8.6929E-01 | 7.2376E-01 | -2.4121E-01 | 0 |
| 11 | -19.777 | -7.3181E-02 | -2.3142E-02 | 5.1423E-02 | -1.9209E-02 | 3.7452E-04 | 1.0473E-03 | -1.4429E-04 |
| 12 | 47.712 | -1.5856E-02 | -6.7974E-02 | 5.7764E-02 | -2.5075E-02 | 6.3794E-03 | -1.0722E-03 | 8.6149E-05 |
| 13 | -74.525 | 1.9543E-02 | -1.0555E-02 | 5.732E-03 | -1.5766E-03 | 2.7772E-04 | -1.3926E-05 | -2.516E-06 |
| 14 | -23.129 | -6.2252E-02 | 3.6464E-02 | 5.3231E-04 | -9.2391E-03 | 4.3303E-03 | -7.8641E-04 | 4.9753E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.0299 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.87 | mm | 0.071 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -39.86 | mm | 0.319 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.46 | mm | 0.0437 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.18 | mm | 0.0414 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
