# Miniature camera lens, 5 elements, 3.815 mm, f/2.4

- lens: US9329363B2/example-5
- source: US9329363B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.815
- f_number: 2.4
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.815 mm at f/2.4, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop |
| 2 | 2.07257 | 0.743 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -3.0078 | 0.1 | air | asphere |
| 4 | -8.40369 | 0.25 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 4.00004 | 0.559 | air | asphere |
| 6 | -1.78418 | 0.65 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.95545 | 0.1 | air | asphere |
| 8 | -8.30585 | 0.397 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -10.11777 | 0.198 | air | asphere |
| 10 | 10.65146 | 0.378 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.24681 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 2 | -10.2025569 | -3.5990526E-02 | 9.141155E-01 | -2.9799887E+00 | 4.4354086E+00 | -3.3838361E+00 | 9.1849741E-01 |
| 3 | 6.9517335 | -5.6984996E-02 | 3.0019403E-01 | -2.0988416E+00 | 4.3150532E+00 | -3.7779373E+00 | 1.2297056E+00 |
| 4 | 9.950525 | 5.1905829E-02 | 4.5746229E-02 | -1.2710359E+00 | 2.4020925E+00 | -1.539532E+00 | 3.5339965E-01 |
| 5 | -21.000005 | 2.1308376E-01 | -3.3815339E-01 | 5.0457693E-01 | -7.3338421E-01 | 6.8904497E-01 | -2.1124122E-01 |
| 6 | -3.4312215 | -5.032244E-02 | 1.1694075E-02 | 2.7478187E-01 | -3.4423354E-01 | 1.8545251E-01 | -4.687914E-02 |
| 7 | -3.7486234 | -2.1497871E-01 | 2.2122702E-01 | 5.332525E-02 | -2.5497961E-01 | 2.8402806E-01 | -1.0372649E-01 |
| 8 | -20.999995 | 1.5639684E-01 | -3.1230146E-01 | 3.8832257E-01 | -3.139604E-01 | 1.3494397E-01 | -2.2825654E-02 |
| 9 | 12.398206 | 2.0843601E-02 | -1.522193E-01 | 3.055313E-01 | -2.6634977E-01 | 1.0547833E-01 | -1.550625E-02 |
| 10 | 10.470652 | -1.4184505E-01 | -8.7702897E-02 | 3.0658147E-01 | -2.2762705E-01 | 7.2947256E-02 | -8.8450707E-03 |
| 11 | -5.1357361 | -2.1937131E-01 | 2.2814255E-01 | -1.0731934E-01 | 2.5055014E-02 | -2.3520886E-03 | -4.1631829E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.815 | mm | 0.0153 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.252 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
