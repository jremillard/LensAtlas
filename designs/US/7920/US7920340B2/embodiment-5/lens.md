# Miniature camera lens, 4 elements, 6.28 mm, f/2.85

- lens: US7920340B2/embodiment-5
- source: US7920340B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.28
- f_number: 2.85
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 6.28 mm at f/2.85,
with a half field of 31.2 degrees.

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
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.308 | air | stop |
| 2 | 1.8976 | 1.006 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.3671 | 0.05 | air | asphere |
| 4 | -5.1851 | 0.376 | 1.621 / 24.4 | element 2, asphere |
| 5 | 9.3971 | 0.804 | air | asphere |
| 6 | -1.88781 | 1.568 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.68263 | 0.596 | air | asphere |
| 8 | -10.2259 | 0.831 | 1.53 / 55.8 | element 4, asphere |
| 9 | 4.0283 | 1.2 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.322 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.263432 | 2.87296E-03 | -1.61869E-02 | 1.8088E-02 | -1.54412E-02 | 0 | 0 | 0 |
| 3 | -126.356 | -4.05955E-02 | -1.57366E-02 | 1.91887E-03 | -2.05296E-03 | 0 | 0 | 0 |
| 4 | -83.1854 | 2.00227E-02 | -8.5415E-03 | 4.17556E-03 | 3.85904E-03 | 0 | 0 | 0 |
| 5 | 38.1373 | 7.7139E-02 | 4.07638E-03 | -8.38807E-03 | 2.25277E-02 | 0 | 0 | 0 |
| 6 | -1.22189 | -5.6532E-02 | -8.24281E-03 | -3.54986E-03 | 2.69981E-03 | -4.71782E-04 | -2.35259E-05 | 1.45228E-04 |
| 7 | -0.808541 | 1.45001E-02 | -3.34731E-03 | 9.79183E-04 | 1.59425E-04 | 3.4293E-05 | -4.78806E-06 | -3.13716E-06 |
| 8 | -26.733 | -2.01101E-02 | 3.93E-03 | -1.56921E-04 | -1.64668E-05 | 5.97365E-07 | 1.97774E-07 | -2.31158E-08 |
| 9 | -17.4675 | -1.99713E-02 | 2.45348E-03 | -2.61699E-04 | 1.18161E-05 | 3.23051E-07 | -1.15837E-08 | -2.79801E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.28 | mm | 0.0251 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.33 | mm | 0.0426 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.7 | mm | 0.0616 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
