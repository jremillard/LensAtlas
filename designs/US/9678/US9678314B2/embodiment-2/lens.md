# Miniature camera lens, 6 elements, 3.359 mm, f/2

- lens: US9678314B2/embodiment-2
- source: US9678314B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.359
- f_number: 2
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.359 mm at f/2, with a half field of
40.3 degrees.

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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop in the patent, stop |
| 2 | 1.28433 | 0.511 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 18.01969 | 0.03 | air | 2 in the patent, asphere |
| 4 | 5.94017 | 0.181 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 2.17418 | 0.326 | air | 4 in the patent, asphere |
| 6 | -3.82868 | 0.182 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | -4.76282 | 0.036 | air | 6 in the patent, asphere |
| 8 | 7.23882 | 0.291 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | 16.0242 | 0.376 | air | 8 in the patent, asphere |
| 10 | -4.08992 | 0.416 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.04107 | 0.4 | air | 10 in the patent, asphere |
| 12 | -2.23731 | 0.266 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 2.07908 | 0.4 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.312 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28974 | 1.7986E-02 | 3.4951E-02 | -3.291E-02 | 1.2056E-03 | 5.543E-02 | 6.5125E-02 | -1.543E-01 |
| 3 | 0 | 2.2751E-02 | -4.9566E-03 | 5.6609E-02 | 3.4404E-03 | -1.0046E-01 | -1.6315E-01 | 3.0269E-02 |
| 4 | 24.53 | -1.808E-02 | 6.076E-02 | 4.9547E-02 | -6.6202E-02 | 2.4742E-02 | 2.5026E-02 | -3.2894E-01 |
| 5 | 0.036699 | 1.4443E-02 | 2.5597E-02 | 1.3377E-01 | 8.3E-02 | -1.5322E-01 | -2.1021E-01 | 1.1049E+00 |
| 6 | 17.824 | -1.887E-02 | -1.207E-01 | -3.7131E-02 | 1.2489E-01 | 2.6992E-01 | 3.0741E-01 | 8.1138E-01 |
| 7 | 24.347 | -5.3974E-03 | -9.2917E-02 | 6.4341E-03 | 1.2526E-01 | 1.6586E-01 | 1.3179E-01 | 8.4201E-02 |
| 8 | 0 | -1.3764E-01 | 3.0359E-02 | 2.4666E-02 | 1.2086E-02 | 2.0051E-02 | 2.04E-02 | -4.5081E-02 |
| 9 | 0 | -1.2636E-01 | -7.5127E-03 | 1.4815E-02 | 9.3526E-03 | 8.2713E-03 | 2.9775E-03 | -5.6693E-03 |
| 10 | 6.7624 | -5.2562E-02 | -2.8823E-02 | 5.5728E-03 | -1.929E-02 | -2.6618E-03 | 4.4693E-03 | 4.6817E-03 |
| 11 | -3.4089 | -8.3429E-02 | 4.7619E-02 | -2.5611E-03 | 1.8981E-04 | -1.2638E-03 | -2.5281E-04 | 2.4732E-04 |
| 12 | -0.14203 | -5.1155E-04 | 1.1539E-02 | 3.5187E-04 | -1.8272E-04 | -2.0032E-05 | 3.5976E-07 | 9.4814E-07 |
| 13 | -23.327 | -5.9953E-02 | 1.3585E-02 | -3.3726E-03 | 2.3138E-04 | 1.3514E-05 | 7.4231E-07 | 1.3426E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.359 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.515 | mm | 0.0201 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.37 | mm | 0.043 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -32.484 | mm | 0.26 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 23.986 | mm | 0.192 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.491 | mm | 0.0199 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.971 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.3 deg | 2.897 | mm | 0.0579 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
