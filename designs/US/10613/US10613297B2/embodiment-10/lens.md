# Miniature camera lens, 6 elements, 4.39 mm, f/2.1

- lens: US10613297B2/embodiment-10
- source: US10613297B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.1
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.39 mm at f/2.1, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.311 | air | stop |
| 2 | 1.97 | 0.538 | 1.545 / 56.1 | element 1, asphere |
| 3 | 17.794 | 0.15 | air | asphere |
| 4 | -129.829 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.298 | 0.384 | air | asphere |
| 6 | -47.351 | 0.509 | 1.614 / 26 | element 3, asphere |
| 7 | -32.434 | 0.288 | air | asphere |
| 8 | -6.96 | 0.808 | 1.545 / 56.1 | element 4, asphere |
| 9 | -1.76 | 0.313 | air | asphere |
| 10 | -47.45 | 0.638 | 1.65 / 21.4 | element 5, asphere |
| 11 | 6.733 | 0.85 | air | asphere |
| 12 | 14.598 | 0.378 | 1.534 / 55.9 | element 6, asphere |
| 13 | 2.041 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.13838 | 1.9729E-03 | 1.1133E-02 | -1.5168E-02 | 1.6272E-02 | -4.6198E-03 | -1.0145E-03 | 9.2202E-08 |
| 3 | 90 | -2.4219E-02 | 3.5243E-03 | 9.5944E-02 | -1.824E-01 | 1.4227E-01 | -4.3606E-02 | 0 |
| 4 | -90 | -7.3782E-02 | 1.2456E-01 | -6.0645E-02 | -4.4533E-02 | 5.954E-02 | -1.8711E-02 | 0 |
| 5 | -89.806 | -2.2403E-02 | 6.7487E-02 | -2.4681E-02 | -4.8307E-02 | 4.3887E-02 | -1.2917E-02 | 0 |
| 6 | 84.369 | -1.2166E-01 | 2.2341E-02 | -4.026E-02 | -2.7996E-02 | 1.0442E-01 | -1.1055E-01 | 3.4831E-02 |
| 7 | -90 | -9.197E-02 | 3.3487E-02 | -5.474E-02 | 6.0184E-02 | -3.4587E-02 | 1.0981E-02 | -1.2645E-03 |
| 8 | 2.6067 | -3.2433E-02 | 2.1876E-02 | -3.0355E-02 | 1.9929E-02 | -4.6375E-03 | 3.7168E-04 | 0 |
| 9 | -0.71047 | 1.7382E-02 | -5.6157E-03 | -8.7173E-03 | 5.4726E-03 | -8.4988E-04 | -4.1953E-04 | 1.6813E-04 |
| 10 | -90 | -3.8008E-03 | -1.4284E-02 | -3.7075E-03 | 4.9663E-03 | -1.9238E-03 | 2.5527E-04 | 0 |
| 11 | 3.3037 | -1.5594E-02 | -1.1162E-02 | 5.0512E-03 | -1.021E-03 | 7.2933E-05 | 4.4474E-06 | -6.8397E-07 |
| 12 | -5.3252 | -1.4055E-01 | 3.9911E-02 | -9.3667E-03 | 3.3809E-03 | -9.4909E-04 | 1.3385E-04 | -7.296E-06 |
| 13 | -0.56679 | -1.4545E-01 | 5.1367E-02 | -1.568E-02 | 3.2642E-03 | -4.2862E-04 | 3.1126E-05 | -9.4871E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.24 | mm | 0.0739 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 165.6 | mm | 1.32 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.1 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.03 | mm | 0.0722 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
