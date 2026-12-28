# Miniature camera lens, 5 elements, 2.24 mm, f/2.08

- lens: US10571660B2/embodiment-7
- source: US10571660B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 2.08
- half_field_deg: 44.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.24 mm at f/2.08, with a half field of 44.6 degrees.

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
- Half field: 44.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.046 | air | stop |
| 2 | 1.67 | 0.382 | 1.545 / 56 | element 1, asphere |
| 3 | 9.04 | 0.196 | air | asphere |
| 4 | 18.676 | 0.468 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.78 | 0.187 | air | asphere |
| 6 | -0.525 | 0.373 | 1.584 / 28.2 | element 3, asphere |
| 7 | -0.757 | 0.03 | air | asphere |
| 8 | 1.586 | 0.254 | 1.607 / 26.6 | element 4, asphere |
| 9 | 0.401 | 0.03 | air | asphere |
| 10 | 0.378 | 0.563 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.65 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.95993 | -5.3312E-02 | -1.7455E+00 | 1.4733E+01 | -7.0949E+01 | 1.2736E+02 | 6.2522E+01 | -3.4963E+02 |
| 3 | 0 | -3.8305E-01 | 5.3339E-01 | -1.1722E+01 | 7.1813E+01 | -2.6681E+02 | 5.2901E+02 | -4.2758E+02 |
| 4 | -1 | -5.1296E-01 | 2.1381E+00 | -2.9188E+01 | 1.6882E+02 | -5.8345E+02 | 1.0364E+03 | -7.1773E+02 |
| 5 | -12.605 | -1.2008E+00 | 2.6418E+00 | -1.0682E+01 | 1.8832E+01 | -1.2935E+01 | 2.8791E+00 | 6.4235E-02 |
| 6 | -2.2256 | -2.2319E+00 | 8.3278E+00 | -1.955E+01 | 2.8116E+01 | -2.0601E+01 | 6.8908E+00 | -8.253E-01 |
| 7 | -2.0735 | -5.6109E-01 | 1.1288E+00 | 4.0166E-01 | -1.5227E+00 | -7.3678E-01 | 2.3079E+00 | -9.0283E-01 |
| 8 | -2.1461 | -4.0335E-01 | 5.0722E-01 | -6.8982E-01 | 6.2387E-01 | -3.692E-01 | 1.1238E-01 | -1.3129E-02 |
| 9 | -6.4023 | -1.5489E-01 | 1.0955E-01 | -9.3464E-02 | 3.5783E-02 | -1.9434E-03 | -1.6255E-03 | 2.3661E-04 |
| 10 | -5.7495 | -1.6039E-01 | 1.7704E-01 | -2.4331E-01 | 1.6407E-01 | -5.4629E-02 | 8.9024E-03 | -5.6951E-04 |
| 11 | -10.065 | -2.1855E-02 | -2.1452E-02 | -2.6094E-03 | 9.5755E-03 | -4.3287E-03 | 7.5756E-04 | -4.601E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.23 | mm | 0.0578 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.96 | mm | 0.00768 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
