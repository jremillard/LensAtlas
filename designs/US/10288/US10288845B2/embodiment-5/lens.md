# Camera lens, 5 elements, 11.99 mm, f/2.65

- lens: US10288845B2/embodiment-5
- source: US10288845B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.99
- f_number: 2.65
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.99 mm at f/2.65, with a half field of 12.5 degrees.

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
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.057 | 2.332 | 1.545 / 56 | element 1, asphere |
| 2 | -13.27 | -0.084 | air | asphere |
| 3 | infinity | 0.125 | air | stop |
| 4 | -12.741 | 0.35 | 1.639 / 23.3 | element 2, asphere |
| 5 | 4.175 | 0.731 | air | asphere |
| 6 | 5.98 | 0.35 | 1.614 / 26 | element 3, asphere |
| 7 | 3.462 | 0.05 | air | asphere |
| 8 | 3.894 | 0.597 | 1.66 / 20.4 | element 4, asphere |
| 9 | 14.301 | 2.449 | air | asphere |
| 10 | -30.646 | 0.353 | 1.544 / 56 | element 5, asphere |
| 11 | 12.556 | 0.41 | air | asphere |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 2.413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.04378 | 1.862E-04 | -4.2563E-04 | 2.8222E-04 | -7.3458E-05 | 7.0575E-06 | 0 | 0 |
| 2 | 19.154 | -4.5821E-02 | 5.5819E-02 | -2.7034E-02 | 6.3001E-03 | -5.6754E-04 | 0 | 0 |
| 4 | 37.439 | -5.0241E-02 | 5.9235E-02 | -2.6277E-02 | 5.7979E-03 | -5.1388E-04 | 0 | 0 |
| 5 | -18.439 | 2.2395E-02 | -1.1786E-02 | 1.3927E-02 | -3.5195E-03 | 1.9193E-04 | 0 | 0 |
| 6 | -33.519 | 6.31E-02 | -1.4043E-01 | 1.2697E-01 | -5.4203E-02 | 1.1726E-02 | -1.0442E-03 | 0 |
| 7 | -12.091 | 2.4386E-01 | -3.4221E-01 | 2.2569E-01 | -7.4941E-02 | 1.1702E-02 | -6.7903E-04 | 0 |
| 8 | 3.6365 | 1.2969E-01 | -1.576E-01 | 7.5901E-02 | -1.4584E-02 | 1.7694E-04 | 1.0933E-04 | 0 |
| 9 | 69.593 | -1.336E-02 | 7.5844E-03 | 1.9334E-02 | -2.8578E-02 | 1.7221E-02 | -4.6538E-03 | 4.7496E-04 |
| 10 | -55.172 | -1.1708E-01 | 3.9312E-02 | -2.2597E-02 | 1.0483E-02 | -3.1906E-03 | 5.9791E-04 | -4.7577E-05 |
| 11 | -82.919 | -1.0385E-01 | 4.0736E-02 | -1.9638E-02 | 7.3054E-03 | -1.7224E-03 | 2.28E-04 | -1.2212E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.99 | mm | 0.048 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.88 | mm | 0.039 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.15 | mm | 0.113 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.93 | mm | 0.0634 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.32 | mm | 0.131 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
