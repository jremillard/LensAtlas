# Telephoto lens, 6 elements, 17.53 mm, f/3.2

- lens: US11391919B2/embodiment-8
- source: US11391919B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.53
- f_number: 3.2
- half_field_deg: 8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 17.53 mm at f/3.2, with a half field of 8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.129 | air |  |
| 2 | 4.045 | 2.316 | 1.534 / 55.9 | element 1, asphere |
| 3 | -14.096 | 0.035 | air | asphere |
| 4 | -19.024 | 0.45 | 1.679 / 18.4 | element 2, asphere |
| 5 | -96.624 | 0.125 | air | asphere |
| 6 | 26.185 | 0.5 | 1.622 / 24.7 | element 3, asphere |
| 7 | 6.107 | 0.351 | air | asphere |
| 8 | infinity | 0.081 | air | stop |
| 9 | 14.936 | 0.745 | 1.515 / 56.6 | element 4, asphere |
| 10 | 13.989 | 1.31 | air | asphere |
| 11 | -9.843 | 0.503 | 1.583 / 30.2 | element 5, asphere |
| 12 | 4.768 | 0.05 | air | asphere |
| 13 | 4.822 | 0.661 | 1.679 / 18.4 | element 6, asphere |
| 14 | 31.681 | 3 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 4.704 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.99824 | 1.1747E-03 | 7.7908E-05 | -1.0764E-05 | -4.1373E-06 | 1.0903E-06 | -1.3586E-07 | 6.8662E-09 |
| 3 | 19.036 | 1.3007E-02 | -8.7458E-03 | 3.1485E-03 | -6.769E-04 | 8.973E-05 | -6.7128E-06 | 2.208E-07 |
| 4 | 48.554 | 3.7822E-02 | -2.3962E-02 | 8.8688E-03 | -2.0516E-03 | 2.9399E-04 | -2.3772E-05 | 8.4028E-07 |
| 5 | -30.035 | 5.6001E-02 | -4.9564E-02 | 2.0536E-02 | -5.2265E-03 | 8.4016E-04 | -7.7626E-05 | 3.1456E-06 |
| 6 | 90 | -1.0878E-03 | -2.6193E-02 | 1.6289E-02 | -4.9899E-03 | 8.865E-04 | -8.6609E-05 | 3.627E-06 |
| 7 | -1.2951 | -3.2625E-02 | 1.8018E-02 | -3.7263E-03 | 4.2216E-04 | -3.3561E-05 | 1.6533E-06 | 0 |
| 9 | 15.033 | 2.8522E-02 | -1.2316E-03 | -1.7148E-03 | 4.363E-04 | -4.568E-05 | 0 | 0 |
| 10 | 0 | 3.3926E-02 | -1.1508E-02 | 5.2013E-04 | 5.0376E-05 | -6.3981E-06 | 0 | 0 |
| 11 | -79.589 | -3.8436E-03 | -2.5464E-02 | 9.012E-03 | -2.6294E-03 | 6.1402E-04 | -5.9927E-05 | 0 |
| 12 | 4.2726 | 3.0502E-04 | -2.0967E-02 | 7.313E-03 | -1.573E-03 | 3.1315E-04 | -3.8271E-05 | 0 |
| 13 | -8.7052 | -3.0572E-03 | 6.4633E-03 | -2.2169E-03 | 4.4896E-04 | -1.0559E-05 | -5.878E-06 | 0 |
| 14 | 52.758 | -1.1114E-02 | 5.4418E-03 | -7.6473E-04 | 6.3035E-04 | -3.8247E-04 | 9.693E-05 | -8.965E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.53 | mm | 0.0701 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.16 | mm | 0.0493 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -34.96 | mm | 0.28 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.93 | mm | 0.103 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -585.18 | mm | 4.68 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.45 | mm | 0.0436 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.29 | mm | 0.0663 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
