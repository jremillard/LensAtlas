# Wide-angle lens, 6 elements, 2.09 mm, f/2.26

- lens: US10317646B2/embodiment-3
- source: US10317646B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.26
- half_field_deg: 62.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging module, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.09 mm at f/2.26, with a half field of 62.4 degrees.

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
- Half field: 62.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.467 | 0.385 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.391 | 0.343 | air | asphere |
| 3 | 1.201 | 0.439 | 1.584 / 28.2 | element 2, asphere |
| 4 | 1.838 | 0.317 | air | asphere |
| 5 | infinity | 0.026 | air | stop |
| 6 | 4.875 | 0.603 | 1.544 / 56 | element 3, asphere |
| 7 | -1.728 | 0.201 | air | asphere |
| 8 | -16.243 | 0.669 | 1.544 / 56 | element 4, asphere |
| 9 | -1.355 | 0.187 | air | asphere |
| 10 | -0.564 | 0.308 | 1.66 / 20.4 | element 5, asphere |
| 11 | -0.989 | 0.09 | air | asphere |
| 12 | 1.399 | 1.031 | 1.544 / 56 | element 6, asphere |
| 13 | 1.756 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 16.644 | 5.8538E-02 | -1.4722E-02 | 3.6619E-03 | -5.8089E-04 | 4.4394E-05 | 0 |
| 2 | -0.66937 | -1.2557E-01 | 9.0619E-02 | -1.6047E-02 | -1.3425E-02 | 4.2669E-03 | 0 |
| 3 | -2.3818 | -4.1228E-02 | -6.4563E-02 | 2.5945E-01 | -2.0742E-01 | 3.7289E-02 | 0 |
| 4 | -1.3393 | 1.4691E-01 | -1.3857E-01 | 2.0076E+00 | -4.3882E+00 | 5.5418E+00 | 0 |
| 6 | -9.3319 | -3.1486E-02 | 1.9287E-01 | -1.1346E+00 | 2.483E+00 | -2.1585E+00 | 0 |
| 7 | -1.0738 | -2.016E-01 | -9.6846E-02 | 5.0528E-02 | 1.1139E-01 | -3.2041E-01 | 0 |
| 8 | -50.231 | -2.2278E-01 | 2.8997E-01 | -8.9989E-01 | 1.5697E+00 | -1.3123E+00 | 4.0299E-01 |
| 9 | -0.44605 | -1.5696E-01 | 1.1343E+00 | -2.9626E+00 | 3.1994E+00 | -1.5506E+00 | 2.7818E-01 |
| 10 | -1.0181 | 1.2336E+00 | -1.182E+00 | -9.075E-02 | 7.097E-01 | -3.939E-01 | 7.1517E-02 |
| 11 | -1.0582 | 6.331E-01 | -5.0727E-01 | 1.8318E-01 | -1.2987E-02 | -7.7105E-03 | 1.3749E-03 |
| 12 | -0.73258 | -2.7993E-01 | 1.4646E-01 | -6.7544E-02 | 1.9228E-02 | -2.8303E-03 | 1.6408E-04 |
| 13 | -1.0051 | -1.058E-01 | 2.7574E-02 | -5.7768E-03 | 7.3155E-04 | -4.8484E-05 | 1.2445E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.00836 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.37 | mm | 0.019 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.73 | mm | 0.0378 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.79 | mm | 0.0223 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.27 | mm | 0.0502 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
