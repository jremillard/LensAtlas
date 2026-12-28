# Miniature camera lens, 5 elements, 3.848 mm, f/2.81

- lens: USRE46034E/example-4
- source: USRE46034E
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.848
- f_number: 2.81
- half_field_deg: 30.32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
9 aspheric surfaces. The focal length is 3.848 mm at f/2.81, with a half field of 30.32 degrees.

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
- Half field: 30.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.566 | 0.55 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -7.023 | 0.15 | air | asphere |
| 4 | -3.536 | 0.3 | 1.6142 / 26 | element 2 |
| 5 | -19.676 | 0.28 | air | asphere |
| 6 | -1.837 | 0.28 | 1.5247 / 56.2 | element 3, asphere |
| 7 | -6.033 | 0.36 | air | asphere |
| 8 | 3.302 | 0.85 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -1.614 | 0.3 | air | asphere |
| 10 | -2.639 | 0.33 | 1.585 / 29 | element 5, asphere |
| 11 | 2.922 | 0.3 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.12 |  |
| 13 | infinity | 0.531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1514551 | 2.041462E-02 | -2.332746E-02 | 0 | 0 |
| 3 | 0.04107515 | 5.196393E-03 | -3.559135E-02 | 0 | 0 |
| 5 | 89.17948 | -2.298304E-02 | 1.782019E-02 | 0 | 0 |
| 6 | -2.682345 | -1.244876E-02 | -4.412886E-02 | -8.375465E-03 | 5.365573E-02 |
| 7 | -12.11874 | 4.641584E-03 | 1.781682E-02 | 1.808663E-02 | 1.095189E-02 |
| 8 | -19.15006 | -2.420006E-02 | -6.347979E-03 | -8.744578E-04 | 8.120666E-04 |
| 9 | 0.0647273 | 1.202224E-01 | -3.910233E-02 | 1.241952E-02 | 4.587975E-05 |
| 10 | 1.948054 | 3.123665E-02 | -3.881734E-02 | 1.645138E-02 | -2.866062E-03 |
| 11 | 1.218782 | -9.899569E-02 | 7.341671E-03 | -9.793363E-04 | -3.286655E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.848 | mm | 0.0154 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
