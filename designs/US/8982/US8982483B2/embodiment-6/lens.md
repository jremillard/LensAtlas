# Miniature camera lens, 4 elements, 4.36 mm, f/2.74

- lens: US8982483B2/embodiment-6
- source: US8982483B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: 2.74
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.36 mm at f/2.74, with a
half field of 32.2 degrees.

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
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.64405 | 0.653 | 1.544 / 55.9 | element 1, asphere |
| 2 | 13.4771 | 0.035 | air | asphere |
| 3 | infinity | 0.226 | air | stop |
| 4 | -3.0026 | 0.513 | 1.633 / 23.4 | element 2, asphere |
| 5 | -7.9576 | 1.102 | air | asphere |
| 6 | 10.9409 | 0.759 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.07536 | 0.532 | air | asphere |
| 8 | -1.12575 | 0.35 | 1.53 / 55.8 | element 4, asphere |
| 9 | -5.6721 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.188 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.397882 | 3.23448E-02 | -1.74693E-02 | 4.61583E-02 | 2.36955E-02 | -5.27921E-02 |
| 2 | 14.2328 | 3.37887E-03 | -4.94509E-02 | 5.12269E-02 | -1.02771E-01 | -1.41578E-03 |
| 4 | 11.8257 | -1.89157E-03 | 1.65693E-01 | -3.87712E-01 | 4.08921E-01 | -5.17754E-04 |
| 5 | 45.5832 | 2.76627E-02 | -4.40089E-03 | 2.64364E-02 | -8.1232E-03 | 7.68124E-03 |
| 6 | 18.2423 | -7.07037E-02 | 3.89685E-03 | -3.22849E-03 | 1.12245E-04 | -5.00956E-04 |
| 7 | 0.297683 | -4.106E-02 | -1.83585E-03 | 2.1235E-02 | -6.53066E-03 | 7.868E-04 |
| 8 | -1.08037 | 1.22857E-02 | 1.84041E-02 | 3.28635E-03 | -2.34833E-03 | 2.34242E-04 |
| 9 | 2.46004 | 5.28734E-02 | -1.76464E-02 | 1.15583E-03 | 2.85897E-04 | -3.96548E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.94 | mm | 0.0635 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.72 | mm | 0.0218 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
