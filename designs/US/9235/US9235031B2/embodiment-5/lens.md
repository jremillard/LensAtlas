# Wide-angle lens, 5 elements, 2.12 mm, f/2.4

- lens: US9235031B2/embodiment-5
- source: US9235031B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.4
- half_field_deg: 53.36
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Wide-angle image taking lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.12 mm at f/2.4, with a half field
of 53.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9468 | 0.31 | 1.544 / 56.5 | element 1, asphere |
| 2 | 3.3116 | 0.44 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 4.5472 | 0.63 | 1.533 / 55.7 | element 2, asphere |
| 5 | -2.4441 | 0.06 | air | asphere |
| 6 | -5.113 | 0.23 | 1.632 / 23 | element 3, asphere |
| 7 | 18.0308 | 0.16 | air | asphere |
| 8 | -3.713 | 1.14 | 1.533 / 56.5 | element 4, asphere |
| 9 | -0.7653 | 0.08 | air | asphere |
| 10 | 1.1969 | 0.39 | 1.632 / 23 | element 5, asphere |
| 11 | 0.6205 | 0.52 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 30 | 2.2739E-01 | -9.1043E-02 | 1.2528E-01 | -1.1631E-01 | 1.1656E-01 | -1.5769E-02 |
| 2 | 4.8101 | 3.9605E-01 | -5.9706E-03 | -2.6657E-01 | 1.3464E+00 | -1.2856E-01 | 1.7483E-04 |
| 4 | -30 | 5.9132E-02 | -4.1236E-01 | 1.4284E+00 | -4.3955E+00 | 8.9302E-02 | -2.3274E-02 |
| 5 | 9.6075 | -6.1325E-01 | 1.454E-01 | 1.6853E-01 | -5.2011E-02 | -1.9808E-01 | -1.1144E-02 |
| 6 | 30 | -7.7511E-01 | 6.6013E-02 | -1.0751E-01 | 8.4355E-01 | 2.0813E-01 | -1.1581E-02 |
| 7 | -30 | -1.2481E-01 | -1.4909E-02 | 1.0364E-01 | -1.3895E-01 | 2.0055E-02 | 3.3171E-02 |
| 8 | 13.802 | 1.1631E-01 | 4.1827E-02 | -1.7449E-01 | -2.2656E-01 | 6.1015E-01 | -3.9226E-01 |
| 9 | -2.7311 | -1.8964E-01 | 8.2915E-02 | -5.3894E-02 | 1.3613E-02 | 9.4759E-03 | -9.4663E-03 |
| 10 | -0.81773 | -2.7338E-01 | 7.1521E-02 | -1.9094E-02 | 1.8713E-03 | 6.2918E-05 | -1.1996E-05 |
| 11 | -2.7328 | -1.1888E-01 | 3.926E-02 | -1.0479E-02 | 1.7172E-03 | -1.4775E-04 | 3.8452E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.32 | mm | 0.115 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.28 | mm | 0.0502 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.76 | mm | 0.0221 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
