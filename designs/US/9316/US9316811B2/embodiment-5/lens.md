# Miniature camera lens, 6 elements, 5.16 mm, f/2.45

- lens: US9316811B2/embodiment-5
- source: US9316811B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.16
- f_number: 2.45
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.16 mm at f/2.45, with a half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 1.843 | 0.654 | 1.544 / 55.9 | element 1, asphere |
| 3 | 21.938 | 0.067 | air | asphere |
| 4 | -6.244 | 0.264 | 1.634 / 23.8 | element 2, asphere |
| 5 | -6.322 | 0.333 | air | asphere |
| 6 | -6.47 | 0.417 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.369 | 0.337 | air | asphere |
| 8 | -2.705 | 0.793 | 1.634 / 23.8 | element 4, asphere |
| 9 | -3.28 | 0.086 | air | asphere |
| 10 | -23.915 | 1.237 | 1.634 / 23.8 | element 5, asphere |
| 11 | 4.344 | 0.291 | air | asphere |
| 12 | 2.535 | 0.652 | 1.562 / 40.5 | element 6, asphere |
| 13 | 2.172 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.056633 | -6.4074E-03 | -1.6631E-02 | 3.6746E-02 | -7.9371E-02 | 6.5299E-02 | -2.8101E-02 | 1.1684E-03 |
| 3 | -90 | -9.5242E-02 | 1.2349E-01 | -1.7981E-01 | 1.8557E-01 | -1.3434E-01 | 3.8545E-02 | -1.3625E-03 |
| 4 | -90 | -1.2723E-01 | 3.586E-01 | -5.4375E-01 | 5.6825E-01 | -3.2931E-01 | 8.1796E-02 | -3.5588E-03 |
| 5 | -1.5445 | 2.5039E-02 | 4.6232E-02 | 5.7505E-02 | -2.0649E-01 | 2.3227E-01 | -8.7346E-02 | 2.7859E-03 |
| 6 | -90 | -3.5096E-02 | -4.6862E-02 | 1.5646E-01 | -2.5149E-01 | 2.0402E-01 | -5.2034E-02 | -8.5479E-04 |
| 7 | 1.6217 | -1.8745E-02 | -5.3864E-04 | 1.1584E-02 | -1.8696E-01 | 3.0035E-01 | -1.9805E-01 | 5.173E-02 |
| 8 | 0.99949 | -2.4891E-03 | -1.0674E-02 | -9.2395E-03 | -9.0033E-02 | 9.8748E-02 | -4.7253E-02 | 7.2978E-03 |
| 9 | -8.7407 | -4.0337E-02 | 4.7067E-02 | -1.0749E-02 | -4.8186E-02 | 4.4229E-02 | -1.5531E-02 | 2.1E-03 |
| 10 | -32.76 | -5.7833E-02 | 4.1441E-02 | -5.4706E-03 | -3.8212E-02 | 3.0971E-02 | -1.0092E-02 | 1.2555E-03 |
| 11 | -37.907 | -5.4865E-02 | 4.1395E-02 | -1.9523E-02 | 5.1597E-03 | -7.6704E-04 | 6.0633E-05 | -1.9989E-06 |
| 12 | -4.3775 | -1.4697E-01 | 6.601E-02 | -1.9885E-02 | 3.888E-03 | -4.5536E-04 | 2.8983E-05 | -7.7291E-07 |
| 13 | -1.1869 | -1.0803E-01 | 3.5469E-02 | -9.6268E-03 | 1.8034E-03 | -2.0793E-04 | 1.2964E-05 | -3.2981E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.16 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2580.16 | mm | 20.6 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 51.19 | mm | 0.41 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -52.37 | mm | 0.419 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -75.92 | mm | 0.607 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 2548.27): near-zero power element; 2580 vs calculated
  2548 is within rounding of the printed radii.
