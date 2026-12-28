# Miniature camera lens, 9 elements, 6.858 mm, f/2

- lens: US11947075B2/embodiment-2
- source: US11947075B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.858
- f_number: 2
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 6.858 mm at f/2, with a half
field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.39 | air | stop in the patent, stop |
| 2 | 3.499 | 0.738 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 10.444 | 0.077 | air | 2 in the patent, asphere |
| 4 | 4.871 | 0.249 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 2.998 | 0.029 | air | 4 in the patent, asphere |
| 6 | 3.313 | 0.652 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 6.702 | 0.455 | air | 6 in the patent, asphere |
| 8 | -32.521 | 1.266 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -32.895 | 0.426 | air | 8 in the patent, asphere |
| 10 | 10.201 | 0.495 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 43.481 | 0.438 | air | 10 in the patent, asphere |
| 12 | -6.143 | 0.237 | 1.64 / 23.54 | 11 in the patent, element 6, asphere |
| 13 | -13.644 | 0.033 | air | 12 in the patent, asphere |
| 14 | 4.164 | 0.436 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 5.125 | 0.25 | air | 14 in the patent, asphere |
| 16 | 7.734 | 1.493 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 9.242 | 0.34 | air | 16 in the patent, asphere |
| 18 | 2.494 | 0.514 | 1.5346 / 55.69 | 17 in the patent, element 9, asphere |
| 19 | 1.759 | 0.7 | air | 18 in the patent, asphere |
| 20 | infinity | 0.11 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.161 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.085368 | 1.0867E-03 | -9.3703E-04 | 4.053E-04 | -1.6381E-04 | 6.5852E-06 | -1.9027E-07 | 1.5686E-07 |
| 3 | -34.472 | -1.9525E-02 | 8.7309E-03 | -2.9444E-03 | 5.5804E-04 | -6.1027E-05 | -1.7806E-06 | 5.11E-07 |
| 4 | -16.355 | -2.89E-02 | 1.2502E-02 | -2.8547E-03 | 5.1984E-04 | -5.4073E-05 | 6.2606E-06 | 1.6416E-09 |
| 5 | -13.077 | 3.8128E-03 | -1.3402E-03 | 2.2709E-03 | -9.312E-04 | 1.8424E-04 | 1.6176E-05 | -2.8625E-06 |
| 6 | -16.073 | 2.2979E-02 | -4.9153E-03 | 9.0544E-04 | -9.7642E-05 | -9.6767E-06 | 9.6054E-06 | 1.7294E-06 |
| 7 | 9.6067 | -5.4116E-03 | 1.4754E-03 | -7.0864E-04 | 4.5396E-06 | -1.4691E-05 | -5.1195E-06 | 1.4715E-06 |
| 8 | -74.927 | -1.0753E-02 | -1.079E-03 | 4.5505E-04 | -1.9696E-04 | -1.418E-06 | 6.876E-06 | -3.719E-07 |
| 9 | -548.15 | -1.4195E-02 | 4.2315E-04 | -9.8153E-05 | 1.8043E-05 | 2.3642E-06 | -7.5366E-08 | -9.7901E-08 |
| 10 | -130.69 | -1.3249E-03 | -2.3515E-03 | 5.9956E-05 | 2.3226E-05 | -1.1612E-07 | -4.0066E-08 | -2.1178E-08 |
| 11 | -5394.5 | -1.5493E-02 | 3.3862E-03 | -8.178E-04 | -1.7561E-04 | 1.0429E-04 | -1.6183E-05 | 8.022E-07 |
| 12 | 4.3393 | -6.2617E-04 | 5.834E-03 | -2.7843E-03 | 5.5012E-04 | -5.5468E-05 | 2.4392E-06 | -8.3426E-09 |
| 13 | 15.417 | -9.1385E-03 | 5.4768E-03 | -1.9215E-03 | 3.1751E-04 | -2.6871E-05 | 9.0084E-07 | -3.7379E-09 |
| 14 | -6.6764 | -1.3203E-02 | 1.7491E-03 | -5.4205E-04 | 6.6339E-05 | -6.0708E-06 | 2.255E-07 | 5.0464E-09 |
| 15 | -1.6508 | -1.015E-02 | 8.2962E-04 | -1.6108E-04 | 1.512E-05 | -6.0001E-07 | 7.9758E-09 | 8.8495E-11 |
| 16 | -1.6508 | -1.2367E-02 | 1.1642E-03 | -1.5574E-04 | 1.4681E-05 | -6.2916E-07 | 6.8151E-09 | 6.6285E-11 |
| 17 | -1.6508 | -6.4843E-03 | 9.5673E-04 | -1.5976E-04 | 1.4818E-05 | -6.1904E-07 | 7.3258E-09 | 8.5674E-11 |
| 18 | -6.7309 | -3.7023E-02 | 4.9745E-03 | -3.6396E-04 | 1.9322E-05 | -7.6608E-07 | 1.8382E-08 | -2.0525E-10 |
| 19 | -4.1134 | -2.4201E-02 | 4.1261E-03 | -4.6488E-04 | 3.2984E-05 | -1.3965E-06 | 3.2499E-08 | -3.2856E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -7.3387E-08 | -2.3035E-08 |
| 3 | 3.2364E-07 | -9.6476E-08 |
| 4 | 3.0037E-07 | -1.3952E-07 |
| 5 | -7.3983E-07 | -6.5328E-08 |
| 6 | 3.0329E-07 | -2.3334E-07 |
| 7 | 1.6623E-07 | -8.531E-08 |
| 8 | -3.8648E-07 | 5.4717E-09 |
| 9 | 8.748E-09 | 2.9026E-09 |
| 10 | 3.5869E-10 | 5.6342E-10 |
| 11 | 1.5132E-09 | 6.2064E-10 |
| 12 | -2.6842E-09 | -1.4529E-09 |
| 13 | 4.7712E-10 | 9.9752E-11 |
| 14 | 3.2074E-10 | 2.3728E-12 |
| 15 | -2.4489E-13 | -1.0323E-13 |
| 16 | 1.7285E-12 | 9.4783E-14 |
| 17 | 5.7277E-13 | -4.5573E-14 |
| 18 | 2.7646E-13 | 1.343E-14 |
| 19 | -2.8408E-13 | 1.8439E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.858 | mm | 0.0274 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.1 deg | 6 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
