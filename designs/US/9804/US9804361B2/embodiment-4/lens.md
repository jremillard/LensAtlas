# Wide-angle lens, 4 elements, 2.298 mm, f/2.8

- lens: US9804361B2/embodiment-4
- source: US9804361B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.298
- f_number: 2.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.298 mm at f/2.8,
with a half field of 70 degrees.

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
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.46690209 | 2.5 | 1.542 / 56.13 | element 1, asphere |
| 2 | 1.962228446 | 2.134 | air | asphere |
| 3 | -10.36011616 | 2.23 | 1.55 / 50.9 | element 2, asphere |
| 4 | -3.757562873 | 1.67 | air | asphere |
| 5 | infinity | 0.441 | air | stop |
| 6 | 3.05376626 | 1.247 | 1.544 / 56.09 | element 3, asphere |
| 7 | -1.602403602 | 0.339 | air | asphere |
| 8 | -1.588929712 | 0.3 | 1.642 / 22.46 | element 4, asphere |
| 9 | -10.89262308 | 1.654 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.13 |  |
| 11 | infinity | 1.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 72.84591 | -1.58058E-04 | 7.383276E-06 | -3.233365E-08 | -3.9689E-10 |
| 2 | -0.2508317 | 3.079482E-03 | -8.998777E-04 | 4.066232E-04 | -8.798391E-05 |
| 3 | -70.66594 | -8.903484E-03 | 8.296409E-04 | -8.071151E-04 | 9.759188E-05 |
| 4 | -5.874358 | -6.756163E-03 | -1.459917E-03 | 3.321152E-04 | -4.517039E-06 |
| 6 | -27.83616 | 9.431562E-02 | -2.116436E-01 | 2.414795E-01 | -2.778326E-01 |
| 7 | 0.8368587 | -1.185368E-02 | -2.013017E-02 | 4.666249E-03 | 1.389478E-04 |
| 8 | 0.3209014 | -2.447575E-02 | -3.292846E-02 | -1.420981E-02 | 2.648137E-02 |
| 9 | -90 | 9.881778E-03 | -7.995588E-03 | 1.10777E-02 | -2.938729E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.298 | mm | 0.00919 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.77804 | mm | 0.0302 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.53483 | mm | 0.0763 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.12631 | mm | 0.017 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.90933 | mm | 0.0233 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -2.93465): the printed focal length is computed at the
  555 nm reference wavelength, the table's indices are d-line values (shifting n to 555 nm
  reproduces it).
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
