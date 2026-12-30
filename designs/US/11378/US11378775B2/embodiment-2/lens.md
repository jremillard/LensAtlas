# Camera lens, 5 elements, 16.439 mm, f/2.5

- lens: US11378775B2/embodiment-2
- source: US11378775B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.439
- f_number: 2.5
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera lens". It has 5 elements and
10 aspheric surfaces. The focal length is 16.439 mm at f/2.5, with a half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.373 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8736 | 4.598 | 1.5439 / 55.95 | element 1, asphere |
| 2 | -57.1741 | 1.33 | air | asphere |
| 3 | -3.4985 | 0.488 | 1.6606 / 20.4 | element 2, asphere |
| 4 | -19.0674 | 0.546 | air | asphere |
| 5 | 15.4276 | 0.669 | 1.6606 / 20.4 | element 3, asphere |
| 6 | -45.3972 | 0.515 | air | asphere |
| 7 | -4.3454 | 0.487 | 1.615 / 25.92 | element 4, asphere |
| 8 | -4.2288 | 0.05 | air | asphere |
| 9 | 5.7136 | 2.231 | 1.5439 / 55.95 | element 5, asphere |
| 10 | 5.9139 | 0.5 | air | asphere |
| 11 | infinity | 6 | 1.7725 / 49.6 |  |
| 12 | infinity | 1.833 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.8363E-05 | 7.3906E-06 | -1.0729E-07 | 0 | 0 | 0 |
| 2 | 0 | -3.9287E-04 | 1.7018E-04 | -1.3108E-05 | 0 | 0 | 0 |
| 3 | -11.254 | 3.7449E-03 | -6.248E-03 | 2.2916E-03 | -3.6772E-04 | 2.1826E-05 | 0 |
| 4 | 0 | 4.5501E-02 | -2.4999E-02 | 6.9076E-03 | -9.0705E-04 | 3.8104E-05 | 1.018E-06 |
| 5 | 0 | 2.1143E-02 | -1.2668E-02 | 1.8083E-03 | 3.0569E-04 | -9.2082E-05 | 6.0773E-06 |
| 6 | 0 | -2.7968E-04 | -2.8025E-03 | -1.1845E-04 | 3.7203E-04 | -7.145E-05 | 4.5193E-06 |
| 7 | 0 | -1.1893E-03 | 6.4305E-03 | -4.424E-03 | 1.6371E-03 | -3.2134E-04 | 2.4943E-05 |
| 8 | -1.6304 | 1.1861E-02 | -5.5245E-03 | 1.7742E-03 | -1.9042E-04 | -2.3993E-05 | 4.6819E-06 |
| 9 | 5.2707 | 1.4485E-03 | -1.2074E-02 | 6.2051E-03 | -1.7497E-03 | 2.5991E-04 | -1.7064E-05 |
| 10 | 6.1276 | -8.7444E-03 | -9.2532E-04 | 7.9874E-04 | -3.9218E-04 | 8.566E-05 | -8.5218E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.439 | mm | 0.0658 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 10.051 | mm | 0.0804 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.569 | mm | 0.0526 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 17.509 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 98.896 | mm | 0.791 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | 62.996 | mm | 0.504 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
