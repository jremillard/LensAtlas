# Miniature camera lens, 4 elements, 4.54 mm, f/2.8

- lens: US8982483B2/embodiment-2
- source: US8982483B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: 2.8
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.54 mm at f/2.8, with a
half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.225 | air | stop |
| 2 | 1.52318 | 0.6 | 1.53 / 55.8 | element 1, asphere |
| 3 | 9.1743 | 0.241 | air | asphere |
| 4 | -3.5229 | 0.557 | 1.633 / 23.4 | element 2, asphere |
| 5 | -19.2308 | 0.807 | air | asphere |
| 6 | 9.2456 | 0.81 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.48029 | 0.782 | air | asphere |
| 8 | -0.54342 | 0.35 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.88894 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.541267 | 2.79529E-02 | 5.4016E-03 | 4.11123E-02 | -4.74664E-02 | 1.59605E-03 |
| 3 | -17.9395 | -3.4571E-02 | -5.87117E-02 | 8.9309E-02 | -1.6899E-01 | -1.41694E-03 |
| 4 | 10.677 | -4.86287E-02 | -3.65322E-02 | 1.40625E-01 | -1.67385E-01 | -5.18903E-04 |
| 5 | 179.481 | -1.2102E-02 | 4.33628E-02 | -6.60412E-03 | 2.57722E-02 | -1.72299E-05 |
| 6 | -20 | -5.23345E-02 | -1.30897E-02 | 7.5402E-04 | -4.44574E-03 | 1.09749E-03 |
| 7 | 0.764142 | -3.57901E-02 | -1.93007E-02 | 1.96426E-02 | -6.48706E-03 | 1.12394E-03 |
| 8 | -1.5792 | 1.18216E-02 | 8.60935E-03 | 3.5389E-03 | -2.10258E-03 | 2.56223E-04 |
| 9 | -2.50088 | 9.32042E-02 | -2.18315E-02 | 1.37442E-05 | 4.37451E-04 | -3.86123E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.91 | mm | 0.0553 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.68 | mm | 0.0294 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.06 | mm | 0.0325 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
