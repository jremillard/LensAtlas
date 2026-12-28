# Miniature camera lens, 4 elements, 3.35 mm, f/1.43

- lens: US10302916B2/embodiment-3
- source: US10302916B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 1.43
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
system, image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces.
The focal length is 3.35 mm at f/1.43, with a half field of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.093 | air | stop |
| 2 | 3.176 | 0.782 | 1.518 / 63.5 | element 1, asphere |
| 3 | -5.959 | 0.059 | air | asphere |
| 4 | infinity | 0.602 | air |  |
| 5 | -3.528 | 0.29 | 1.66 / 20.4 | element 2, asphere |
| 6 | -10.072 | 0.327 | air | asphere |
| 7 | -1.279 | 0.596 | 1.544 / 55.9 | element 3, asphere |
| 8 | -1.315 | 0.035 | air | asphere |
| 9 | 1.159 | 0.773 | 1.544 / 55.9 | element 4, asphere |
| 10 | 1.234 | 1 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.437 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -12.792 | 3.4463E-02 | -4.3445E-02 | -5.4711E-03 | 1.6594E-02 | -1.0628E-02 | 2.1684E-06 | 0 |
| 3 | 4.9381 | -2.5544E-02 | -3.7956E-02 | 2.0276E-02 | -9.4654E-03 | 1.0425E-03 | 3.8306E-07 | 0 |
| 5 | 5.4835 | 5.4975E-03 | -2.2711E-01 | 3.5699E-01 | -3.0168E-01 | 1.3683E-01 | -2.2916E-02 | 0 |
| 6 | -8.4782 | 8.5254E-02 | -2.0396E-01 | 1.1267E-01 | 5.6054E-02 | -1.131E-01 | 5.6141E-02 | -9.2784E-03 |
| 7 | -0.81256 | 5.0552E-01 | -7.3819E-01 | 6.453E-01 | -3.1055E-01 | 8.4132E-02 | -1.0581E-02 | 1.6668E-04 |
| 8 | -0.42846 | 1.0973E-01 | -2.9879E-01 | 5.4602E-01 | -5.63E-01 | 3.3693E-01 | -1.0064E-01 | 1.1584E-02 |
| 9 | -1.914 | -1.6131E-01 | 9.5357E-02 | -3.3332E-02 | 5.6737E-03 | 4.5887E-05 | -1.5183E-04 | 1.4215E-05 |
| 10 | -1.7069 | -1.4957E-01 | 7.5757E-02 | -2.8062E-02 | 6.5737E-03 | -8.5692E-04 | 4.963E-05 | -6.7366E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.38 | mm | 0.067 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.72 | mm | 0.142 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.58 | mm | 0.0606 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
