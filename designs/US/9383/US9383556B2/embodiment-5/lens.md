# Miniature camera lens, 4 elements, 5.39 mm, f/2.75

- lens: US9383556B2/embodiment-5
- source: US9383556B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 2.75
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, imaging
device and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length is 5.39
mm at f/2.75, with a half field of 30.9 degrees.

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
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.247 | air | stop |
| 2 | 1.793 | 0.802 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.694 | 0.441 | air | asphere |
| 4 | -1.727 | 0.654 | 1.65 / 21.5 | element 2, asphere |
| 5 | -2.609 | 0.223 | air | asphere |
| 6 | -3.009 | 0.474 | 1.514 / 56.8 | element 3, asphere |
| 7 | -1.941 | 1.432 | air | asphere |
| 8 | -2.511 | 0.4 | 1.535 / 55.7 | element 4, asphere |
| 9 | -7.435 | 0.7 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.736 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.49663 | 2.3265E-02 | -1.0216E-02 | 3.799E-02 | -4.3756E-02 | 2.4369E-02 | -5.7362E-03 | 0 |
| 3 | -90 | 6.1346E-03 | -2.5845E-02 | 2.3079E-02 | -2.6499E-02 | 4.3648E-03 | 0 | 0 |
| 4 | -0.94734 | 2.7577E-04 | 4.5001E-02 | -1.2782E-01 | 1.3894E-01 | -5.3883E-02 | 0 | 0 |
| 5 | -32.63 | -1.4485E-01 | 3.0085E-01 | -3.3148E-01 | 2.1182E-01 | -6.7546E-02 | 1.0981E-02 | 0 |
| 6 | 1.2246 | 4.544E-02 | -2.6595E-02 | 6.8031E-02 | -7.9894E-02 | 2.9612E-02 | -2.351E-03 | 0 |
| 7 | -14.26 | -1.7018E-01 | 2.0725E-01 | -1.574E-01 | 9.1873E-02 | -4.0515E-02 | 1.0484E-02 | -1.1102E-03 |
| 8 | -0.90956 | 3.747E-02 | -3.4606E-03 | -1.6441E-03 | 2.0051E-04 | 3.6204E-05 | -3.9025E-06 | 0 |
| 9 | -90 | -2.3454E-03 | 2.9832E-03 | -1.5971E-03 | -3.7747E-05 | 1.0269E-04 | -1.8484E-05 | 1.1126E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.1 | mm | 0.0888 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.25 | mm | 0.074 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.3 | mm | 0.0584 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
