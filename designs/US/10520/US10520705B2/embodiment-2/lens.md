# Miniature camera lens, 6 elements, 5.45 mm, f/1.85

- lens: US10520705B2/embodiment-2
- source: US10520705B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 1.85
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 5.45 mm at f/1.85, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.695 | air | stop |
| 2 | 1.897 | 0.909 | 1.545 / 56.1 | element 1, asphere |
| 3 | 7.462 | 0.131 | air | asphere |
| 4 | 10.489 | 0.2 | 1.671 / 19.3 | element 2, asphere |
| 5 | 4.515 | 0.337 | air | asphere |
| 6 | infinity | 0.158 | air |  |
| 7 | 15.703 | 0.369 | 1.614 / 26 | element 3, asphere |
| 8 | 12.615 | 0.306 | air | asphere |
| 9 | 9.984 | 0.403 | 1.607 / 26.6 | element 4, asphere |
| 10 | 9.176 | 0.49 | air | asphere |
| 11 | 22.072 | 0.683 | 1.544 / 56 | element 5, asphere |
| 12 | -2.037 | 0.332 | air | asphere |
| 13 | -4.932 | 0.455 | 1.534 / 55.9 | element 6, asphere |
| 14 | 2.043 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.578 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.024993 | -3.9718E-03 | 1.2075E-02 | -1.0264E-02 | 4.0559E-03 | -1.0676E-04 | -2.1422E-04 | 0 |
| 3 | 17.623 | -4.2427E-02 | -2.1055E-03 | 4.8299E-02 | -5.0679E-02 | 2.2009E-02 | -3.606E-03 | 0 |
| 4 | 45.181 | -1.0867E-01 | 1.1862E-01 | -4.0954E-02 | -1.476E-02 | 1.6326E-02 | -3.5173E-03 | 0 |
| 5 | 6.1054 | -6.8062E-02 | 9.3591E-02 | -2.508E-02 | -1.3831E-02 | 1.0253E-02 | 0 | 0 |
| 7 | -65.993 | -7.712E-02 | 5.807E-02 | -7.3146E-02 | 4.752E-02 | -1.8856E-02 | 2.9777E-03 | 0 |
| 8 | 34.429 | -9.9868E-02 | 5.794E-02 | -2.1849E-02 | -4.1952E-02 | 5.4847E-02 | -2.7289E-02 | 5.0562E-03 |
| 9 | -5.903 | -1.2463E-01 | 5.9295E-02 | -2.6985E-02 | 4.7629E-03 | 1.6534E-03 | -1.4552E-03 | 2.4072E-04 |
| 10 | -10.671 | -1.0347E-01 | 3.6231E-02 | -1.4482E-02 | 6.5773E-03 | -1.8098E-03 | 2.6477E-04 | -1.7035E-05 |
| 11 | 45.281 | 2.8818E-03 | -2.8012E-02 | 9.6762E-03 | -1.5745E-03 | -2.8573E-04 | 2.4537E-04 | -5.5781E-05 |
| 12 | -5.9073 | 1.9962E-02 | -2.7583E-02 | 1.4069E-02 | -4.0048E-03 | 7.5039E-04 | -9.5578E-05 | 7.5288E-06 |
| 13 | -3.2001 | -1.0585E-01 | 4.1257E-02 | -6.1809E-03 | 2.7194E-04 | 4.1515E-05 | -7.0362E-06 | 4.4634E-07 |
| 14 | -12.56 | -7.3112E-02 | 3.1577E-02 | -9.5385E-03 | 1.9491E-03 | -2.7237E-04 | 2.5253E-05 | -1.4611E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 5.5494E-06 | -2.0819E-07 |
| 12 | -2.9182E-07 | 2.8827E-09 |
| 13 | -1.3066E-08 | 1.3654E-10 |
| 14 | 4.7437E-08 | -6.604E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.41 | mm | 0.0353 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.98 | mm | 0.0958 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -109.5 | mm | 0.876 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -230.3 | mm | 1.84 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.65 | mm | 0.0212 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
