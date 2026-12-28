# Miniature camera lens, 6 elements, 5.11 mm, f/2.15

- lens: US10031318B2/embodiment-2
- source: US10031318B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 2.15
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.11 mm at f/2.15, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 2.153 | 0.584 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.454 | 0.133 | air | asphere |
| 4 | 15.63 | 0.257 | 1.66 / 20.4 | element 2, asphere |
| 5 | 5.247 | 0.223 | air | asphere |
| 6 | infinity | 0.15 | air |  |
| 7 | infinity | 0.832 | 1.544 / 55.9 | element 3, asphere |
| 8 | -8.564 | 0.142 | air | asphere |
| 9 | -16.608 | 0.482 | 1.639 / 23.5 | element 4, asphere |
| 10 | 63.912 | 0.432 | air | asphere |
| 11 | 3.111 | 0.699 | 1.544 / 55.9 | element 5, asphere |
| 12 | 9.214 | 0.611 | air | asphere |
| 13 | 5.64 | 0.551 | 1.515 / 56.5 | element 6, asphere |
| 14 | 1.67 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.421 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.34257 | -4.585E-03 | 6.599E-03 | -1.4134E-02 | 1.111E-02 | -3.41E-03 | -4.8699E-04 | 0 |
| 3 | 77.964 | -2.7479E-02 | 1.6212E-02 | -3.8659E-03 | -8.6678E-03 | 8.3662E-03 | -3.2869E-03 | 0 |
| 4 | -90 | -5.6441E-02 | 5.4052E-02 | -1.2757E-02 | -1.5194E-02 | 1.8821E-02 | -5.931E-03 | 0 |
| 5 | -89.35 | 2.5843E-02 | -6.4085E-02 | 1.222E-01 | -1.1832E-01 | 6.1407E-02 | -1.0926E-02 | 0 |
| 7 | 0 | -5.2754E-02 | -5.8743E-05 | -3.4193E-02 | 4.1863E-02 | -3.0101E-02 | 1.0311E-02 | 0 |
| 8 | 25.378 | -1.0071E-01 | 4.7918E-02 | -2.1664E-02 | -5.2037E-03 | 8.9216E-03 | -3.0744E-03 | 3.1345E-04 |
| 9 | 13.778 | -1.3965E-01 | 1.0816E-01 | -4.2285E-02 | 1.2599E-03 | 4.6132E-03 | -1.2904E-03 | 0 |
| 10 | -1.4264 | -1.1914E-01 | 7.4346E-02 | -2.2474E-02 | 1.7221E-03 | 1.4359E-03 | -6.3155E-04 | 8.9175E-05 |
| 11 | -14.471 | 2.2192E-02 | -4.6873E-02 | 2.9017E-02 | -1.5631E-02 | 5.4362E-03 | -1.0725E-03 | 8.9285E-05 |
| 12 | -73.793 | 6.5315E-02 | -3.6874E-02 | 9.6453E-03 | -1.4718E-03 | 1.3059E-04 | -5.8567E-06 | 8.1105E-08 |
| 13 | -1.6851 | -1.3605E-01 | 4.9379E-02 | -1.0334E-02 | 1.4732E-03 | -1.4382E-04 | 8.6589E-06 | -2.4157E-07 |
| 14 | -5.5848 | -6.5013E-02 | 2.1144E-02 | -5.0958E-03 | 8.0564E-04 | -8.2387E-05 | 4.9024E-06 | -1.2637E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.09 | mm | 0.0967 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.75 | mm | 0.126 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.59 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.3 | mm | 0.0664 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.84 | mm | 0.0387 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
