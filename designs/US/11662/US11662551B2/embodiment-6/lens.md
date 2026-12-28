# Miniature camera lens, 4 elements, 3.95 mm, f/1

- lens: US11662551B2/embodiment-6
- source: US11662551B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 1
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.95 mm at f/1, with a half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.875 | air | stop |
| 2 | 2.294 | 1.086 | 1.66 / 20.4 | element 1, asphere |
| 3 | 2.7 | 0.277 | air | asphere |
| 4 | 1.737 | 0.377 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.436 | 0.429 | air | asphere |
| 6 | infinity | 0.267 | air |  |
| 7 | -20.628 | 1.587 | 1.66 / 20.4 | element 3, asphere |
| 8 | -6.197 | 0.222 | air | asphere |
| 9 | 1.889 | 0.701 | 1.66 / 20.4 | element 4, asphere |
| 10 | 1.463 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7224 | 2.1342E-02 | -1.3507E-02 | 1.3721E-02 | -6.9393E-03 | 1.8835E-03 | -2.4687E-04 | 9.9218E-06 |
| 3 | 0.64882 | -4.0973E-02 | -1.1611E-02 | 1.3662E-02 | -7.6821E-03 | 2.0811E-03 | -2.6579E-04 | 1.0391E-05 |
| 4 | -1.8361 | 6.1946E-03 | -3.4356E-02 | 3.0616E-02 | -4.7089E-02 | 2.9626E-02 | -7.6548E-03 | 7.0805E-04 |
| 5 | 1.1972 | 1.528E-02 | -4.6947E-02 | 7.6292E-03 | -8.9709E-03 | 1.7539E-03 | 3.1117E-03 | -1.0363E-03 |
| 7 | 88.407 | -4.7687E-02 | 2.8385E-01 | -1.0376E+00 | 2.0485E+00 | -2.433E+00 | 1.7797E+00 | -7.8523E-01 |
| 8 | -19.039 | -2.4662E-01 | 3.2101E-01 | -2.9921E-01 | 1.9371E-01 | -8.4965E-02 | 2.454E-02 | -4.405E-03 |
| 9 | -13.413 | -1.8612E-01 | 1.1153E-01 | -4.3055E-02 | 1.0472E-02 | -1.2301E-03 | -1.9921E-05 | 2.2946E-05 |
| 10 | -1.4493 | -2.0607E-01 | 1.207E-01 | -5.1327E-02 | 1.5427E-02 | -3.1964E-03 | 4.3905E-04 | -3.759E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 1.9182E-01 | -1.9946E-02 |
| 8 | 4.4013E-04 | -1.8561E-05 |
| 9 | -2.4015E-06 | 8.2522E-08 |
| 10 | 1.7965E-06 | -3.6391E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.19 | mm | 0.0895 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.55 | mm | 0.0604 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.86 | mm | 0.103 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.39 | mm | 0.227 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- The focus on the axis is not sharp with the printed numbers and F-number. The aspheric terms are
  printed with few digits, and rounding alone can cause this.
