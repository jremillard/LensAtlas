# Miniature camera lens, 3 elements, 3.16 mm, f/3.12

- lens: US9030761B2/embodiment-2
- source: US9030761B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 3.12
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 3.16 mm at f/3.12, with a half field of
40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.055 | air | stop |
| 2 | 1.852 | 0.521 | 1.693 / 33.7 | element 1, asphere |
| 3 | 2.719 | 0.762 | air | asphere |
| 4 | -3.645 | 0.35 | 1.514 / 56.8 | element 2, asphere |
| 5 | -4.516 | 0.254 | air | asphere |
| 6 | 0.813 | 0.433 | 1.535 / 55.7 | element 3, asphere |
| 7 | 1.027 | 1 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.90188 | -4.2278E-02 | 9.275E-01 | -5.0579E+00 | 1.198E+01 | -9.6876E+00 |
| 3 | 4.5981 | 3.4524E-02 | -8.3971E-02 | 2.037E-02 | 4.6109E-02 | 7.1763E-02 |
| 4 | 1.4994 | 3.6911E-02 | 3.1918E-01 | -5.7959E-01 | 4.3179E-01 | -1.2595E-01 |
| 5 | 3.3576 | -4.2633E-01 | 8.6566E-01 | -8.4257E-01 | 4.2929E-01 | -9.199E-02 |
| 6 | -3.6772 | 9.7693E-02 | -9.8964E-02 | 3.6012E-02 | -6.7022E-03 | 4.9719E-04 |
| 7 | -1.24 | -6.6071E-02 | -1.5953E-02 | 1.0381E-02 | -2.1259E-03 | 1.4974E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.72 | mm | 0.0538 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -42.56 | mm | 0.34 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.27 | mm | 0.0342 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
