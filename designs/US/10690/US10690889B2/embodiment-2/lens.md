# Miniature camera lens, 5 elements, 8.539 mm, f/1.8

- lens: US10690889B2/embodiment-2
- source: US10690889B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.539
- f_number: 1.8
- half_field_deg: 14.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 8.539 mm at
f/1.8, with a half field of 14.98 degrees.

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
- Half field: 14.985 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.303 | air | stop |
| 2 | 8.261790636 | 0.597 | 1.5441 / 56.0637 | element 1, asphere |
| 3 | 33.88528486 | 0.1 | air | asphere |
| 4 | 4.871581331 | 0.602 | 1.5441 / 56.0637 | element 2, asphere |
| 5 | -10.64941939 | 0.112 | air | asphere |
| 6 | 16.66358676 | 0.423 | 1.5441 / 56.0637 | element 3, asphere |
| 7 | 7.498968538 | 0.141 | air | asphere |
| 8 | 39.92299055 | 0.557 | 1.66099 / 20.3809 | element 4, asphere |
| 9 | 3.421821492 | 2.283 | air | asphere |
| 10 | 2.663392777 | 2 | 1.5441 / 56.0637 | element 5, asphere |
| 11 | 3.85755117 | 0.696 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.135 |  |
| 13 | infinity | 2.655 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.5184188 | 3.117864E-03 | -4.246085E-04 |
| 3 | 0 | -3.773439E-03 | 2.016456E-04 |
| 4 | 0 | -1.53883E-02 | 5.55763E-04 |
| 5 | 0 | 1.31353E-02 | -7.759606E-04 |
| 6 | 0 | 6.067038E-03 | 1.338885E-04 |
| 7 | 0 | -3.655604E-03 | -1.186778E-04 |
| 8 | 0 | 1.285862E-02 | -4.433928E-04 |
| 9 | 0 | -1.269065E-02 | 2.016342E-03 |
| 10 | -2.294827 | 3.028643E-03 | -8.845356E-04 |
| 11 | 0.9205219 | -1.293221E-03 | -1.779086E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.53867 | mm | 0.0342 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 19.8518 | mm | 0.159 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.20831 | mm | 0.0497 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.3924 | mm | 0.203 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.6472 | mm | 0.0452 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.90408 | mm | 0.0792 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -5.69671): focal lengths are computed at the patent's
  555 nm reference wavelength, the table indices are d-line; at the 555 nm index the element gives
  the printed value.
