# Miniature camera lens, 6 elements, 3.79 mm, f/2.25

- lens: US9958645B2/embodiment-1
- source: US9958645B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.25
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.79 mm at f/2.25, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.235 | air | stop |
| 2 | 1.485 | 0.472 | 1.544 / 56 | element 1, asphere |
| 3 | 18.408 | 0.05 | air | asphere |
| 4 | 14.539 | 0.23 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.419 | 0.276 | air | asphere |
| 6 | infinity | -0.035 | air |  |
| 7 | 4.168 | 0.36 | 1.544 / 56 | element 3, asphere |
| 8 | 11.507 | 0.49 | air | asphere |
| 9 | -13.826 | 0.3 | 1.583 / 30.2 | element 4, asphere |
| 10 | -43.791 | 0.063 | air | asphere |
| 11 | 2.638 | 0.429 | 1.544 / 56 | element 5, asphere |
| 12 | 2.277 | 0.258 | air | asphere |
| 13 | 1.371 | 0.541 | 1.56 / 45 | element 6, asphere |
| 14 | 1.204 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.346 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.53695 | 7.6282E-03 | -8.9622E-03 | 5.6135E-02 | -2.8923E-01 | 3.8355E-01 | -2.6006E-01 | 0 |
| 3 | 90 | -2.2807E-01 | 7.0956E-01 | -1.3437E+00 | 1.3738E+00 | -9.1497E-01 | 2.7222E-01 | 0 |
| 4 | 90 | -2.9749E-01 | 1.2344E+00 | -2.5331E+00 | 3.2861E+00 | -2.543E+00 | 8.9437E-01 | 0 |
| 5 | 0.9953 | -1.4778E-01 | 6.8924E-01 | -1.2979E+00 | 1.6045E+00 | -9.4434E-01 | 1.7056E-01 | 0 |
| 7 | -88.464 | 3.331E-02 | -3.405E-01 | 9.6768E-01 | -1.7668E+00 | 1.752E+00 | -6.3185E-01 | 0 |
| 8 | -62.533 | -7.118E-02 | 4.3696E-02 | -3.0378E-01 | 7.0739E-01 | -8.9737E-01 | 5.9159E-01 | 0 |
| 9 | 6.1779 | -5.5811E-02 | 2.9374E-01 | -5.9229E-01 | 5.3693E-01 | -2.5762E-01 | 4.7933E-02 | 0 |
| 10 | -6.9501 | -8.609E-02 | 2.3757E-01 | -3.6011E-01 | 2.6646E-01 | -1.0325E-01 | 2.0344E-02 | -1.6519E-03 |
| 11 | -0.1999 | -6.8754E-03 | -8.6616E-02 | 3.4879E-02 | -3.0795E-02 | 2.4379E-02 | -7.8685E-03 | 8.7347E-04 |
| 12 | -28.852 | 1.0027E-01 | -7.6371E-02 | -1.7364E-02 | 3.2676E-02 | -1.4691E-02 | 2.947E-03 | -2.2058E-04 |
| 13 | -4.5174 | -3.5462E-01 | 3.1669E-01 | -1.9589E-01 | 6.9339E-02 | -1.3387E-02 | 1.3279E-03 | -5.3261E-05 |
| 14 | -1.441 | -3.7424E-01 | 2.6097E-01 | -1.2747E-01 | 3.7556E-02 | -6.3029E-03 | 5.5506E-04 | -1.9884E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.8 | mm | 0.0944 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -34.76 | mm | 0.278 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -52.78 | mm | 0.422 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 108.17 | mm | 0.865 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
