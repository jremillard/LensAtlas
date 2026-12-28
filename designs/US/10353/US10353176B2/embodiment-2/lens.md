# Wide-angle lens, 6 elements, 1.82 mm, f/2.15

- lens: US10353176B2/embodiment-2
- source: US10353176B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: 2.15
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.82 mm at f/2.15, with a half field of 61.5 degrees.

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
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.051 | air | stop |
| 2 | -73.624 | 0.233 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.289 | 0.04 | air | asphere |
| 4 | 1.969 | 0.289 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.691 | 0.041 | air | asphere |
| 6 | 1.703 | 0.205 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.904 | 0.193 | air | asphere |
| 8 | -8.503 | 0.895 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.72 | 0.035 | air | asphere |
| 10 | 11.484 | 0.2 | 1.66 / 20.4 | element 5, asphere |
| 11 | 1.299 | 0.073 | air | asphere |
| 12 | 0.545 | 0.317 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.472 | 0.6 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0000000038204 | -3.5976E-01 | 4.9508E-02 | -1.7741E+00 | -6.8961E+00 | 0 | 0 | 0 |
| 3 | -8.3535 | -1.2902E+00 | 2.6092E-01 | -3.3705E+00 | 4.1787E+00 | 0 | 0 | 0 |
| 4 | -32.725 | -1.2274E-01 | -3.117E+00 | 8.9051E+00 | -3.2953E+01 | 4.4392E+01 | 0 | 0 |
| 5 | -8.6693 | -3.437E-01 | 3.8982E-01 | -2.2767E+00 | 2.9747E+00 | -1.8582E+00 | 0 | 0 |
| 6 | -90 | 1.9379E-01 | -6.3712E+00 | 2.2105E+01 | -3.4783E+01 | 2.6996E+01 | -8.5154E+00 | 6.2275E-03 |
| 7 | -16.308 | -2.5135E-01 | -7.3921E-01 | 2.343E+00 | -2.3465E+00 | 9.7004E-01 | -1.5722E-01 | 0 |
| 8 | -13.538 | -5.3833E-02 | 3.6343E-01 | -4.8555E-01 | 3.4115E-01 | -1.1287E-01 | 1.0454E-02 | 0 |
| 9 | -2.1731 | -3.5055E-01 | 7.0894E-01 | -1.2485E+00 | 1.4294E+00 | -8.2115E-01 | 2.2532E-01 | -2.3893E-02 |
| 10 | -1 | 8.6096E-02 | 3.7309E-02 | -2.1282E-01 | 1.9002E-01 | -8.2483E-02 | 1.7398E-02 | -1.4024E-03 |
| 11 | -25.576 | 3.3247E-01 | -4.0733E-01 | 2.4803E-01 | -9.2143E-02 | 2.0437E-02 | -2.4296E-03 | 1.1688E-04 |
| 12 | -4.4458 | 2.8642E-02 | -1.3831E-01 | 6.6043E-02 | -1.173E-02 | 5.1829E-04 | 7.2059E-05 | -6.3265E-06 |
| 13 | -2.9594 | -8.6949E-02 | -4.7564E-04 | 8.4105E-03 | -4.0905E-03 | 1.076E-03 | -1.4038E-04 | 6.8346E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.99 | mm | 0.176 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.33 | mm | 0.0586 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.41 | mm | 0.139 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.39 | mm | 0.0111 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.24 | mm | 0.0179 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.27 | mm | 0.0982 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
