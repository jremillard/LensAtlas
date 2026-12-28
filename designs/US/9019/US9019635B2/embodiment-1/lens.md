# Miniature camera lens, 6 elements, 5 mm, f/2.03

- lens: US9019635B2/embodiment-1
- source: US9019635B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.03
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens assembly
and optical imaging device". It has 6 elements and 12 aspheric surfaces. The focal length is 5 mm at
f/2.03, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.372 | air | stop |
| 2 | 2.101 | 0.731 | 1.544 / 55.9 | element 1, asphere |
| 3 | 30.457 | 0.078 | air | asphere |
| 4 | 44.486 | 0.231 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.294 | 0.528 | air | asphere |
| 6 | -28.307 | 0.9 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.867 | 0.489 | air | asphere |
| 8 | -1.9 | 0.27 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.932 | 0.035 | air | asphere |
| 10 | 4.657 | 0.811 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.472 | 0.678 | air | asphere |
| 12 | -2.321 | 0.402 | 1.544 / 55.9 | element 6, asphere |
| 13 | 4.509 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.25779 | 2.2459E-03 | -2.0452E-03 | 1.0162E-02 | -1.4537E-02 | 1.022E-02 | -2.93E-03 |
| 3 | -1 | -4.8538E-02 | 5.4316E-02 | -1.0241E-02 | -2.7731E-02 | 2.3082E-02 | -6.2508E-03 |
| 4 | 34.381 | -1.0551E-01 | 1.3912E-01 | -7.4895E-02 | 8.7794E-04 | 1.9197E-02 | -6.2225E-03 |
| 5 | -25.736 | -4.5101E-02 | 8.5513E-02 | -5.0072E-02 | 1.1554E-02 | 4.3069E-03 | -3.8226E-04 |
| 6 | -1 | -6.0335E-02 | -8.316E-03 | -1.0175E-03 | 5.1926E-03 | -9.8834E-03 | 4.5185E-03 |
| 7 | -1.0004 | -3.1065E-02 | -1.8047E-02 | 2.1933E-03 | 7.1165E-04 | -3.9624E-04 | 1.5021E-04 |
| 8 | -3.7924 | 1.4155E-01 | -1.8442E-01 | 1.2359E-01 | -5.9401E-02 | 1.6688E-02 | -1.8921E-03 |
| 9 | -0.20376 | 8.1796E-02 | -6.4062E-02 | 3.3388E-02 | -1.4873E-02 | 3.8332E-03 | -3.6395E-04 |
| 10 | -42.168 | -7.5583E-02 | 4.2286E-02 | -1.4343E-02 | 2.0688E-03 | -1.0669E-04 | 1.364E-06 |
| 11 | -4.5412 | -3.0976E-02 | 1.5882E-03 | 8.4103E-03 | -3.3817E-03 | 5.2187E-04 | -2.9925E-05 |
| 12 | -3.7804 | -2.9198E-02 | 7.285E-03 | -7.5013E-04 | 2.0121E-05 | 5.539E-06 | -4.7471E-07 |
| 13 | -2.115 | -3.0744E-02 | 5.2855E-03 | -7.3914E-04 | 6.4427E-05 | -3.6881E-06 | 1.0755E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.41 | mm | 0.0753 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.72 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.39 | mm | 0.0751 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.76 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
