# Wide-angle lens, 6 elements, 2.03 mm, f/2.23

- lens: US10564394B2/example-5
- source: US10564394B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.23
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 2.03 mm at f/2.23, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.355 | 1.5348 / 55.66 | element 1, asphere |
| 2 | 2.245 | 0.846 | air | asphere |
| 3 | infinity | -0.064 | air | stop |
| 4 | 1.543 | 0.562 | 1.5443 / 55.86 | element 2, asphere |
| 5 | -4.878 | 0.125 | air | asphere |
| 6 | 5.402 | 0.23 | 1.6503 / 21.54 | element 3, asphere |
| 7 | 2.674 | 0.11 | air | asphere |
| 8 | 43.709 | 0.629 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -0.77 | 0.035 | air | asphere |
| 10 | -3.328 | 0.365 | 1.6391 / 23.25 | element 5, asphere |
| 11 | 8.919 | 0.281 | air | asphere |
| 12 | 2.717 | 0.38 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 0.896 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.72875E-01 | -1.08661E-01 | 4.63623E-02 | -1.34416E-02 | 1.73868E-03 | 0 | 0 |
| 2 | 0 | 3.20721E-01 | -1.05164E-01 | 1.24568E-01 | -6.53543E-02 | 0 | 0 | 0 |
| 4 | 0 | 5.88135E-03 | -3.11728E-01 | 9.08916E-01 | -2.76101E+00 | 0 | 0 | 0 |
| 5 | 0 | -3.90211E-01 | 3.43197E-01 | -1.28559E+00 | 7.27879E-02 | 0 | 0 | 0 |
| 6 | 0 | -6.47512E-01 | -2.66901E-01 | 2.49035E+00 | -9.45186E+00 | 1.0542E+01 | 0 | 0 |
| 7 | 0 | -4.11872E-01 | 5.93659E-01 | -1.06887E+00 | 5.54355E-01 | 1.967E-01 | 0 | 0 |
| 8 | 0 | -2.70368E-01 | 1.73821E+00 | -4.33791E+00 | 5.68448E+00 | -4.10168E+00 | 1.20191E+00 | 0 |
| 9 | -3.26363 | -2.10367E-01 | 6.12589E-01 | -4.87581E-01 | -1.99787E+00 | 5.71799E+00 | -5.45873E+00 | 1.87436E+00 |
| 10 | 0 | 4.46342E-01 | -5.73026E-01 | -4.61254E-02 | 2.6899E-01 | -1.2026E-01 | 2.84071E-02 | -4.72685E-03 |
| 11 | 0 | 3.14351E-01 | -5.39626E-01 | 3.43589E-01 | -8.77252E-02 | -6.14956E-03 | 8.1503E-03 | -1.33079E-03 |
| 12 | 0 | -2.41376E-01 | 4.85809E-02 | -8.64242E-03 | 4.35727E-02 | -3.15635E-02 | 8.641E-03 | -8.53991E-04 |
| 13 | -4.82616 | -1.70148E-01 | 9.37351E-02 | -5.01025E-02 | 1.64341E-02 | -2.76239E-03 | 1.82605E-04 | 1.15576E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.22 | mm | 0.0178 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.42 | mm | 0.0674 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.42 | mm | 0.0114 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.75 | mm | 0.03 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 2.28 | mm | 0.0456 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
