# Wide-angle lens, 6 elements, 1.24 mm, f/2.05

- lens: US10782506B2/embodiment-6
- source: US10782506B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.24
- f_number: 2.05
- half_field_deg: 89.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal
length is 1.24 mm at f/2.05, with a half field of 89.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.262 | 0.75 | 1.835 / 42.7 | element 1 |
| 2 | 1.999 | 0.839 | air |  |
| 3 | -1.523 | 0.736 | 1.544 / 56 | element 2, asphere |
| 4 | -1.166 | 0.03 | air | asphere |
| 5 | 1.826 | 0.31 | 1.544 / 56 | element 3, asphere |
| 6 | 4.813 | 0.002 | air | asphere |
| 7 | infinity | 0.339 | air | stop |
| 8 | 2.289 | 0.844 | 1.544 / 56 | element 4, asphere |
| 9 | -0.936 | 0.152 | air | asphere |
| 10 | -0.312 | 0.228 | 1.66 / 20.4 | element 5, asphere |
| 11 | -0.828 | 0.03 | air | asphere |
| 12 | 0.529 | 0.34 | 1.544 / 56 | element 6, asphere |
| 13 | 1.172 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.9335 | -1.0763E-01 | 2.1921E-01 | -1.0601E-01 | 1.0217E-02 | 0 |
| 4 | -0.32088 | 4.3118E-01 | -1.9142E-01 | 1.5723E-01 | 3.8311E-01 | 0 |
| 5 | -0.29557 | -6.4719E-02 | 1.0698E-01 | -6.8161E-01 | 0 | 0 |
| 6 | 58.433 | -9.6105E-01 | 1.0642E+00 | -1.7274E+00 | 0 | 0 |
| 8 | -11.793 | -3.2419E-01 | 4.8745E-01 | -3.8016E+00 | 5.2937E+00 | 0 |
| 9 | -0.80797 | 4.5509E-03 | -3.5305E+00 | 1.2224E+01 | -1.7407E+01 | 9.6546E+00 |
| 10 | -3.2414 | -1.6387E+00 | 5.08E+00 | -7.4846E+00 | 6.2495E+00 | -2.4899E+00 |
| 11 | -4.5791 | -4.455E-01 | 2.1965E+00 | -3.2512E+00 | 2.306E+00 | -6.6621E-01 |
| 12 | -6.441 | 5.6089E-02 | -5.0549E-01 | 4.1099E-01 | -1.0649E-01 | 5.6796E-03 |
| 13 | -0.7577 | -2.7169E-01 | -1.2904E-01 | 1.7761E-01 | -8.2823E-02 | 1.6374E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.22 | mm | 0.0418 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.35 | mm | 0.0108 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.92 | mm | 0.00736 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
