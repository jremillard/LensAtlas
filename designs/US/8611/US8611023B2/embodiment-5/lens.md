# Miniature camera lens, 5 elements, 3.88 mm, f/2.6

- lens: US8611023B2/embodiment-5
- source: US8611023B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.6
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.88 mm at f/2.6, with a
half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.85449 | 0.434 | 1.544 / 55.9 | element 1, asphere |
| 2 | -18.3257 | -0.046 | air | asphere |
| 3 | infinity | 0.185 | air | stop |
| 4 | -2.62714 | 0.275 | 1.634 / 23.8 | element 2, asphere |
| 5 | -10.6838 | 0.137 | air | asphere |
| 6 | 1.71959 | 0.388 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.88518 | 0.775 | air | asphere |
| 8 | 18.7266 | 0.665 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.98502 | 0.353 | air | asphere |
| 10 | -23.2554 | 0.335 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.48534 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.04133 | -3.72709E-02 | -5.7089E-02 | -2.01721E-01 | 1.451E-01 | -6.47158E-02 | 0 |
| 2 | 0.252259 | -1.62365E-01 | -7.00355E-02 | 2.03786E-01 | -2.2583E-01 | 6.09088E-02 | 0 |
| 4 | -14.7225 | 1.25808E-01 | -4.05603E-02 | 2.55327E-01 | -2.44271E-01 | 7.67983E-02 | 0 |
| 5 | -24.5788 | 2.19168E-01 | 1.90717E-02 | -3.26648E-02 | -1.3993E-01 | 1.18929E-01 | 0 |
| 6 | 1.20193 | -1.97406E-01 | 1.40958E-01 | -2.16976E-01 | 1.47844E-01 | -8.08689E-02 | 0 |
| 7 | -0.337885 | -1.03159E-01 | 3.99708E-02 | 1.63057E-02 | -5.11385E-02 | 2.06055E-02 | 0 |
| 8 | -1 | 5.6689E-04 | 3.24355E-02 | -6.77651E-02 | 3.99654E-02 | -8.69691E-03 | -6.58077E-04 |
| 9 | -7.51156 | 3.1154E-02 | -1.64369E-02 | -6.12682E-03 | 4.00683E-03 | 1.13484E-03 | -6.09007E-04 |
| 10 | 58.2839 | -1.01482E-01 | -4.08179E-02 | 3.02361E-02 | -2.33927E-03 | -3.06772E-04 | -6.69366E-05 |
| 11 | -4.55709 | -1.21442E-01 | 3.93112E-02 | -1.18864E-02 | 2.58909E-03 | -3.25976E-04 | 1.61496E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.57 | mm | 0.0446 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.71 | mm | 0.158 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
