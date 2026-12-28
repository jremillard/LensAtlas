# Miniature camera lens, 3 elements, 3.77 mm, f/2.8

- lens: US7692874B2/example-4
- source: US7692874B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.8
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Wide-angle optical system and
imaging apparatus using the same". It has 3 elements and 6 aspheric surfaces. The focal length is
3.77 mm at f/2.8, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 3.076 | 1.11 | 1.53071 / 55.69 | element 1, asphere |
| 3 | -1.651 | 0.42 | air | asphere |
| 4 | -0.838 | 0.8 | 1.63259 / 23.27 | element 2, asphere |
| 5 | -1.568 | 0.4 | air | asphere |
| 6 | 3.271 | 1.39 | 1.53071 / 55.69 | element 3, asphere |
| 7 | 2.771 | 0.74 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.561 | -4.45188E-02 | -2.78685E-02 | -4.80497E-02 | 0 |
| 3 | -1.11 | -7.35754E-02 | -2.18139E-03 | 8.64574E-03 | -1.50468E-02 |
| 4 | -0.906 | 1.4087E-01 | 1.10717E-01 | -7.36659E-02 | 1.76769E-02 |
| 5 | -0.424 | 6.85954E-02 | 5.20628E-02 | -1.17039E-02 | 1.12392E-03 |
| 6 | -15.009 | -1.96223E-02 | -7.6026E-03 | 3.02406E-03 | -7.56075E-04 |
| 7 | -2.04 | -4.50247E-02 | 6.82918E-03 | -1.05009E-03 | 3.98509E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.23 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.8 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf` (calculated 1.24044): printed BF 1.23; the table spaces give 1.238 and the
  paraxial focus 1.240 (rounding in the patent).
