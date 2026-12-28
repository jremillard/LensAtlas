# Wide-angle lens, 6 elements, 1.04 mm, f/2.04

- lens: US10782506B2/embodiment-5
- source: US10782506B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 2.04
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal
length is 1.04 mm at f/2.04, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.686 | 0.4 | 1.772 / 49.6 | element 1 |
| 2 | 1.138 | 1.112 | air |  |
| 3 | -2.883 | 1.267 | 1.544 / 56 | element 2, asphere |
| 4 | -0.886 | 0.03 | air | asphere |
| 5 | 5.021 | 0.3 | 1.544 / 56 | element 3, asphere |
| 6 | 8.927 | -0.056 | air | asphere |
| 7 | infinity | 0.467 | air | stop |
| 8 | 4.124 | 0.545 | 1.544 / 56 | element 4, asphere |
| 9 | -1.161 | 0.137 | air | asphere |
| 10 | -0.442 | 0.26 | 1.66 / 20.4 | element 5, asphere |
| 11 | -1.241 | 0.058 | air | asphere |
| 12 | 1.03 | 0.418 | 1.544 / 56 | element 6, asphere |
| 13 | 4.671 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.652 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.24651 | -1.2155E-01 | 2.198E-02 | 3.5614E-02 | 2.454E-02 | -2.3345E-02 | 0 | 0 |
| 4 | -2.5979 | 3.0336E-01 | -9.5831E-01 | 2.1115E+00 | -2.5659E+00 | 1.4789E+00 | 0 | 0 |
| 5 | -6.9507 | -1.4564E-01 | 6.7138E-01 | -3.6475E+00 | 7.5622E+00 | -7.3583E+00 | 0 | 0 |
| 6 | 15.217 | -1.1974E+00 | 2.6741E+00 | -5.5773E+00 | 6.0555E+00 | -2.6877E+00 | 0 | 0 |
| 8 | -16.075 | -3.3081E-01 | -7.7425E-02 | 3.7411E+00 | -1.3155E+01 | 1.2909E+01 | 0 | 0 |
| 9 | -0.18109 | -1.5186E-01 | 7.2148E-01 | -5.0959E+00 | 8.3864E+00 | -3.2362E+00 | 0 | 0 |
| 10 | -3.0895 | -3.7292E-01 | 1.5504E+00 | -9.1921E+00 | 2.0421E+01 | -1.3857E+01 | 1.3593E-01 | 0 |
| 11 | -23.79 | -2.186E-01 | 1.6651E+00 | -5.6014E+00 | 1.1264E+01 | -1.0591E+01 | 3.6652E+00 | 0 |
| 12 | -2.7794 | -5.6866E-01 | 1.4422E+00 | -2.7778E+00 | 3.452E+00 | -2.4824E+00 | 9.4417E-01 | -1.4863E-01 |
| 13 | -0.000016907 | 5.0383E-02 | -1.6696E-01 | 1.6806E-01 | -2.1307E-01 | 2.5022E-01 | -1.4283E-01 | 2.8816E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.91 | mm | 0.0153 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.92 | mm | 0.0154 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.53 | mm | 0.164 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
