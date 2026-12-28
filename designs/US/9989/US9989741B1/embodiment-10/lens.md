# Camera lens, 5 elements, 10.65 mm, f/2.83

- lens: US9989741B1/embodiment-10
- source: US9989741B1
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.65
- f_number: 2.83
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 10.65 mm at f/2.83, with a half field of 15.2 degrees.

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
- Half field: 15.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.423 | air | stop |
| 2 | 3.675 | 1.738 | 1.545 / 56.1 | element 1, asphere |
| 3 | -4.417 | 0.157 | air | asphere |
| 4 | -2.086 | 1.211 | 1.584 / 28.2 | element 2, asphere |
| 5 | -10.799 | 0.07 | air | asphere |
| 6 | 4.774 | 1.22 | 1.661 / 20.3 | element 3, asphere |
| 7 | 4.426 | 0.543 | air | asphere |
| 8 | 5.909 | 0.835 | 1.661 / 20.3 | element 4, asphere |
| 9 | 96.188 | 0.556 | air | asphere |
| 10 | -10.716 | 0.367 | 1.639 / 23.3 | element 5, asphere |
| 11 | 10.868 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 2.705 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.029885 | -2.925E-03 | -4.8923E-04 | 9.0594E-05 | -1.2895E-04 | 3.2263E-05 | -3.4646E-06 | 0 |
| 3 | -1.7229 | 2.3447E-02 | 4.1572E-03 | -1.2013E-02 | 5.1551E-03 | -9.2707E-04 | 6.0736E-05 | 0 |
| 4 | -2.1608 | 8.2888E-02 | -3.4271E-02 | 5.6926E-03 | 2.8687E-04 | -1.9116E-04 | 1.3504E-05 | 0 |
| 5 | -98.287 | 7.5736E-02 | -5.9608E-02 | 2.4307E-02 | -3.2935E-03 | -4.8759E-04 | 1.2656E-04 | 0 |
| 6 | -0.82265 | 4.1663E-03 | -3.0062E-02 | 1.3158E-02 | -1.8038E-04 | -9.664E-04 | 1.5847E-04 | 0 |
| 7 | 2.1198 | -5.506E-02 | 2.5081E-02 | -2.1507E-02 | 1.2173E-02 | -3.41E-03 | 3.7642E-04 | 0 |
| 8 | 10.128 | -1.5226E-02 | 1.961E-02 | -2.2334E-02 | 1.0635E-02 | -2.4185E-03 | 1.794E-04 | 3.6599E-06 |
| 9 | -99 | -8.2139E-04 | 2.7103E-02 | -2.2259E-02 | 7.0397E-03 | -3.567E-05 | -5.0494E-04 | 8.1077E-05 |
| 10 | -36.318 | -1.1398E-01 | 7.2537E-02 | -5.2477E-02 | 2.7164E-02 | -9.3666E-03 | 1.894E-03 | -1.7175E-04 |
| 11 | 20.512 | -9.4007E-02 | 5.5681E-02 | -3.553E-02 | 1.7019E-02 | -5.3297E-03 | 9.5214E-04 | -7.2538E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.65 | mm | 0.0426 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.66 | mm | 0.0373 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 232.81 | mm | 1.86 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.5 | mm | 0.076 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.39 | mm | 0.0671 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
