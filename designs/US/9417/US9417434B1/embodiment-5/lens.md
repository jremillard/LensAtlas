# Miniature camera lens, 6 elements, 4.69 mm, f/2.65

- lens: US9417434B1/embodiment-5
- source: US9417434B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 2.65
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.69 mm at f/2.65, with a half field of 22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.521 | 0.587 | 1.535 / 55.7 | element 1, asphere |
| 2 | 5.473 | 0.032 | air | asphere |
| 3 | 6.195 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 4 | 2.991 | 0.105 | air | asphere |
| 5 | infinity | 0.039 | air | stop |
| 6 | 2.039 | 0.795 | 1.544 / 55.9 | element 3, asphere |
| 7 | 8.8 | 0.367 | air | asphere |
| 8 | -1.879 | 0.799 | 1.64 / 23.3 | element 4, asphere |
| 9 | -3.723 | 0.445 | air | asphere |
| 10 | -2.217 | 0.23 | 1.535 / 55.7 | element 5, asphere |
| 11 | 45.872 | 0.05 | air | asphere |
| 12 | -43.29 | 0.691 | 1.64 / 23.3 | element 6, asphere |
| 13 | -5.825 | 0.2 | air | asphere |
| 14 | infinity | 0.24 | 1.517 / 64.2 |  |
| 15 | infinity | 0.132 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.3003 | -2.5446E-02 | -2.9499E-02 | 3.7232E-02 | -7.8839E-02 | 7.0235E-02 | -2.5091E-02 |
| 2 | -1 | -1.2561E-01 | 1.5512E-01 | -5.4824E-02 | -1.3807E-01 | 2.1461E-01 | -8.5981E-02 |
| 3 | 22.771 | -1.9626E-01 | 3.0768E-01 | -2.6844E-01 | 2.0226E-02 | 1.6763E-01 | -7.7997E-02 |
| 4 | -29.2 | -8.6845E-02 | 1.8907E-01 | -1.8925E-01 | 1.6763E-01 | -5.226E-02 | 9.1113E-02 |
| 6 | -1 | -1.35E-01 | 1.9922E-01 | -8.8442E-02 | 3.3669E-02 | 2.4023E-01 | -1.383E-01 |
| 7 | -27.887 | -9.1241E-02 | -1.066E-01 | 4.5814E-02 | -6.0048E-02 | -7.3616E-02 | 2.2832E-01 |
| 8 | -1 | -2.0584E-01 | -3.4022E-01 | 2.6534E-01 | -1.1288E+00 | 7.6579E-01 | 1.2798E-01 |
| 9 | 1.9261 | 6.1546E-02 | -1.3483E-01 | 1.1067E-01 | -4.3896E-02 | -1.3494E-02 | 1.6888E-02 |
| 10 | -6.0186 | -2.1709E-01 | -5.572E-02 | 6.4902E-02 | 2.2069E-02 | -8.9877E-02 | 4.8084E-02 |
| 11 | -50 | -2.5969E-01 | 9.2062E-02 | 2.4941E-03 | -2.5139E-02 | 1.6174E-02 | -3.3216E-03 |
| 12 | 6.4452 | 4.1015E-02 | -1.1685E-02 | 2.3468E-03 | -3.1345E-04 | 5.7533E-05 | -1.0724E-05 |
| 13 | -90 | 5.8884E-02 | -2.1723E-02 | 2.0073E-03 | 6.8454E-04 | -1.5921E-04 | 4.485E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.3 | mm | 0.0744 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.68 | mm | 0.0374 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.14 | mm | 0.0571 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.44 | mm | 0.0835 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
