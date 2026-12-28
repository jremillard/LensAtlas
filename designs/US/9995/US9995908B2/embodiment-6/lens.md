# Miniature camera lens, 4 elements, 3.15 mm, f/2.05

- lens: US9995908B2/embodiment-6
- source: US9995908B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.15
- f_number: 2.05
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.15 mm at f/2.05, with a half field of 41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.177 | air | stop |
| 2 | 1.559 | 0.673 | 1.534 / 55.9 | element 1, asphere |
| 3 | 15.005 | 0.339 | air | asphere |
| 4 | -2.529 | 0.329 | 1.671 / 19.5 | element 2, asphere |
| 5 | 20 | 0.175 | air | asphere |
| 6 | 2.313 | 0.518 | 1.559 / 40.4 | element 3, asphere |
| 7 | -4.761 | 0.415 | air | asphere |
| 8 | 1.474 | 0.443 | 1.559 / 40.4 | element 4, asphere |
| 9 | 0.939 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3698 | -2.2915E-02 | 3.706E-01 | -1.5253E+00 | 3.001E+00 | -3.0526E+00 | 1.158E+00 | 0 |
| 3 | 63.832 | -1.6219E-01 | 2.5008E-01 | -1.2548E+00 | 2.2E+00 | -1.8168E+00 | 5.6804E-01 | 0 |
| 4 | -50.878 | -8.0212E-01 | 1.5751E+00 | -3.1828E+00 | 5.3355E+00 | -4.4749E+00 | 1.3985E+00 | 0 |
| 5 | -80.914 | -5.0455E-01 | 3.4463E-01 | 6.1083E-01 | -1.4919E+00 | 1.6268E+00 | -6.4645E-01 | 0 |
| 6 | -5.8278 | -7.362E-02 | -2.6326E-01 | 5.9626E-01 | -5.9049E-01 | 3.1539E-01 | -8.9663E-02 | 1.0773E-02 |
| 7 | -7.8996 | 1.4036E-01 | -3.7157E-01 | 4.561E-01 | -2.933E-01 | 1.0522E-01 | -2.0295E-02 | 1.6401E-03 |
| 8 | -1.699 | -3.605E-01 | 1.9057E-02 | 1.0739E-01 | -5.6199E-02 | 1.2928E-02 | -1.4541E-03 | 6.4275E-05 |
| 9 | -3.1904 | -2.019E-01 | 8.4957E-02 | -2.2749E-02 | 2.7859E-03 | 1.3255E-04 | -6.3499E-05 | 3.9831E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.15 | mm | 0.0126 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.33 | mm | 0.0266 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.59 | mm | 0.0527 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
