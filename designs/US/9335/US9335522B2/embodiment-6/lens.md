# Wide-angle lens, 6 elements, 2.68 mm, f/2.2

- lens: US9335522B2/embodiment-6
- source: US9335522B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.2
- half_field_deg: 45.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 2.68 mm at f/2.2, with a half field of 45.8 degrees.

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
- Half field: 45.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.294 | 0.362 | 1.535 / 55.7 | element 1, asphere |
| 2 | -73.965 | 0.05 | air | asphere |
| 3 | infinity | 0.102 | air | stop |
| 4 | 3.297 | 0.257 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.593 | 0.212 | air | asphere |
| 6 | 24.021 | 0.63 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.484 | 0.335 | air | asphere |
| 8 | -0.555 | 0.292 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.176 | 0.05 | air | asphere |
| 10 | 1.655 | 0.503 | 1.544 / 55.9 | element 5, asphere |
| 11 | 62.182 | 0.107 | air | asphere |
| 12 | 0.796 | 0.381 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.694 | 0.7 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.59052 | -3.4576E-02 | -2.901E-02 | 3.2161E-02 | -8.3464E-02 | 0 | 0 | 0 |
| 2 | -90 | -1.5018E-01 | 1.8868E-01 | -3.1467E-01 | 1.4791E-01 | 0 | 0 | 0 |
| 4 | -12.409 | -2.633E-01 | 1.9743E-01 | -1.4566E-01 | -1.932E-01 | 0 | 0 | 0 |
| 5 | -14.795 | -1.9025E-01 | 8.8017E-02 | -3.3703E-01 | 6.6534E-01 | -5.0733E-01 | 0 | 0 |
| 6 | -90 | -9.4103E-02 | -2.1095E-01 | 7.6987E-01 | -2.4226E+00 | 3.5134E+00 | -1.7116E+00 | 0 |
| 7 | 1.0237 | 2.3114E-02 | -1.9784E-01 | 4.2743E-01 | -5.2503E-01 | 8.3439E-03 | 3.3499E-01 | -5.1143E-04 |
| 8 | -1.172 | 5.5203E-01 | -1.6449E+00 | 3.2564E+00 | -4.4693E+00 | 3.4664E+00 | -1.0295E+00 | -3.5569E-05 |
| 9 | -1.0084 | -3.4267E-02 | 7.1264E-02 | -1.36E-01 | 1.732E-01 | -9.1062E-02 | 2.0744E-02 | 0 |
| 10 | -8.9211 | 1.1582E-01 | -7.3613E-02 | 4.8594E-03 | 3.3333E-03 | -7.1246E-04 | 1.072E-05 | 0 |
| 11 | 90 | 2.8197E-01 | -1.9848E-01 | 5.2537E-02 | -3.2388E-03 | -9.3312E-04 | 1.1959E-04 | 0 |
| 12 | -3.8206 | -2.84E-02 | -8.3572E-02 | 3.2041E-02 | 4.0962E-03 | -4.0023E-03 | 7.1728E-04 | -4.1569E-05 |
| 13 | -3.2682 | -2.0288E-02 | -7.321E-02 | 4.9387E-02 | -1.5258E-02 | 2.5578E-03 | -2.2612E-04 | 8.2122E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.17 | mm | 0.177 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.99 | mm | 0.0159 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 33.88 | mm | 0.271 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 33.5342): nearly powerless last element, so its
  printed focal length is very sensitive to rounding; 33.88 vs 33.53.
