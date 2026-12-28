# Wide-angle lens, 5 elements, 2.27 mm, f/2.5

- lens: US8508861B2/embodiment-5
- source: US8508861B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.27
- f_number: 2.5
- half_field_deg: 68
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd from the patent "Image lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 2.27 mm at f/2.5, with a half field of 68
degrees.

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
- Half field: 68.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.1238 | 1.3 | 1.535 / 56.3 | element 1, asphere |
| 2 | 1.6 | 3.382 | air | asphere |
| 3 | -41.7548 | 1.8 | 1.633 / 23.4 | element 2, asphere |
| 4 | -4.1154 | 0.379 | air | asphere |
| 5 | infinity | 0.173 | air | stop |
| 6 | -13.587 | 1.244 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.78113 | 0.08 | air | asphere |
| 8 | 17.7305 | 0.4 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.04781 | 0.2 | air | asphere |
| 10 | 5.2426 | 1.096 | 1.535 / 56.3 | element 5, asphere |
| 11 | -5.2619 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.7 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 1.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.541742 | 5.36621E-04 | -6.95998E-05 | 1.88527E-06 | -1.47662E-08 | 0 | 0 |
| 2 | -0.763361 | 1.10464E-02 | 1.17812E-03 | 3.04088E-04 | -2.42901E-07 | 0 | 0 |
| 3 | 101.413 | -1.33802E-02 | -2.51058E-04 | -4.45323E-04 | 9.34199E-05 | 0 | 0 |
| 4 | -25.4194 | -4.33064E-02 | 1.85721E-02 | -5.78485E-03 | 8.00866E-04 | 0 | 0 |
| 6 | 0 | -9.03057E-03 | -3.37789E-02 | 3.1321E-02 | -2.24938E-02 | 0 | 0 |
| 7 | 0.337664 | 3.96691E-02 | -3.78724E-02 | 2.06769E-02 | -4.19004E-03 | 0 | 0 |
| 8 | -50 | -6.2613E-02 | -1.76049E-02 | 1.48399E-02 | -3.40618E-03 | 0 | 0 |
| 9 | -3.25544 | -3.87142E-02 | 8.447E-03 | -6.21278E-04 | -1.77892E-04 | 0 | 0 |
| 10 | 1.34016 | 1.45063E-02 | -9.82087E-03 | 2.57506E-03 | -2.5226E-04 | -1.48324E-05 | 3.6107E-06 |
| 11 | -2.12649 | -3.76575E-03 | -1.21103E-03 | 8.83866E-04 | -4.51049E-05 | 3.59946E-06 | 3.69559E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.27 | mm | 0.00908 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.86 | mm | 0.0309 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.08 | mm | 0.0566 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
