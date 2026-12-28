# Wide-angle lens, 6 elements, 2.65 mm, f/2.25

- lens: US10025072B2/embodiment-5
- source: US10025072B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.65
- f_number: 2.25
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.65 mm at f/2.25, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.099 | air | stop |
| 2 | 1.482 | 0.373 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.921 | 0.193 | air | asphere |
| 4 | 212.307 | 0.345 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.046 | -0.217 | air | asphere |
| 6 | infinity | 0.349 | air |  |
| 7 | -5.24 | 0.254 | 1.66 / 20.4 | element 3, asphere |
| 8 | 16.965 | 0.154 | air | asphere |
| 9 | -1.798 | 0.538 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.674 | 0.03 | air | asphere |
| 11 | -2.317 | 0.305 | 1.66 / 20.4 | element 5, asphere |
| 12 | -2.407 | 0.03 | air | asphere |
| 13 | 1.902 | 0.42 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.635 | 0.65 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.863 | -6.8888E-02 | -4.8205E-01 | 4.3644E+00 | -2.4683E+01 | 6.1533E+01 | -6.0214E+01 | 0 |
| 3 | -67.965 | 6.2564E-02 | -7.7961E-01 | 1.7363E+00 | -6.9137E+00 | 9.7064E+00 | -8.3154E+00 | 0 |
| 4 | -70.653 | -2.5162E-01 | 8.0584E-01 | -1.2193E+01 | 5.319E+01 | -1.2672E+02 | 1.1059E+02 | 0 |
| 5 | -4.886 | -2.0825E-01 | -1.2789E+00 | 3.6628E+00 | -9.2547E+00 | 9.5236E+00 | -1.6768E+00 | 0 |
| 7 | -77.491 | -6.6501E-01 | -2.0282E-01 | 2.6971E-01 | -4.0071E+00 | 1.127E+01 | -1.0482E+01 | 3.2392E+00 |
| 8 | -19.663 | -5.3579E-01 | 5.0073E-01 | -1.4266E+00 | 2.4991E+00 | -2.3536E+00 | 1.2548E+00 | -2.6066E-01 |
| 9 | -1.948 | -4.7533E-01 | 3.441E-01 | -9.8454E-01 | 3.2639E+00 | -3.5255E+00 | 1.5158E+00 | -2.254E-01 |
| 10 | -2.0371 | -4.0321E-01 | 1.0898E+00 | -3.4355E+00 | 5.8448E+00 | -4.634E+00 | 1.7014E+00 | -2.3103E-01 |
| 11 | -1.9306 | 4.7267E-01 | -5.4359E-01 | 3.425E-01 | -1.445E-01 | 2.4296E-02 | 2.3753E-03 | -8.069E-04 |
| 12 | -89.996 | 2.781E-01 | -3.092E-01 | 1.7834E-01 | -7.1643E-02 | 1.8822E-02 | -2.7139E-03 | 1.5529E-04 |
| 13 | -16.048 | -1.2464E-01 | 2.8187E-02 | 1.083E-02 | -6.7758E-03 | 1.4366E-03 | -1.414E-04 | 5.3887E-06 |
| 14 | -5.0926 | -1.533E-01 | 8.6297E-02 | -3.929E-02 | 1.1894E-02 | -2.124E-03 | 1.9887E-04 | -7.4637E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.65 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.16 | mm | 0.0333 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.31 | mm | 0.0585 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.04 | mm | 0.0483 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 271.68 | mm | 2.17 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.99 | mm | 0.0159 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
