# Wide-angle lens, 5 elements, 0.91 mm, f/2

- lens: US11092776B2/example-1
- source: US11092776B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.91
- f_number: 2
- half_field_deg: 103.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 0.91 mm at f/2, with a half field of 103.3 degrees.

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
- Half field: 103.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 11.0833 | 1 | 1.743 / 49.22 | element 1 |
| 3 | 2.8975 | 2.9725 | air |  |
| 4 | 28 | 0.5 | 1.544 / 55.86 | element 2, asphere |
| 5 | 1.8 | 0.258 | air | asphere |
| 6 | 5.937 | 2.234 | 1.661 / 20.37 | element 3, asphere |
| 7 | 9.3708 | 0.9405 | air | asphere |
| 8 | infinity | 0.3216 | air | stop |
| 9 | 2.1474 | 1.8256 | 1.593 / 67 | element 4 |
| 10 | -1.8107 | 0.05 | air |  |
| 11 | 35.7629 | 0.6778 | 1.661 / 20.37 | element 5, asphere |
| 12 | 15.384 | 0.3339 | air | asphere |
| 13 | infinity | 0.61 | 1.517 / 64.17 |  |
| 14 | infinity | 1.2597 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.252007E-03 | -1.750921E-02 | 7.968623E-03 | -1.641113E-03 | 1.647444E-04 | -6.491633E-06 |
| 5 | -8.296859 | 2.245371E-01 | -9.348062E-02 | 1.135399E-02 | 0 | 0 | 0 |
| 6 | 0 | 1.090518E-01 | 4.251684E-03 | -1.501351E-02 | 2.756414E-03 | -2E-16 | 0 |
| 7 | 0 | 1.068062E-01 | 6.573617E-04 | 2.197422E-02 | 0 | 0 | 0 |
| 11 | 0 | -3.073312E-02 | -1.547005E-01 | 1.41918E-01 | -9.514866E-02 | 0 | 0 |
| 12 | 0 | 1.514929E-02 | -5.967331E-02 | 2.155799E-02 | -8.351687E-03 | 1.537473E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.91 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.85 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
