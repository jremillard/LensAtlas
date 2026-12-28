# Wide-angle lens, 6 elements, 1.76 mm, f/2.3

- lens: US10782506B2/embodiment-9
- source: US10782506B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.76
- f_number: 2.3
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.76 mm at f/2.3, with a half field of 60.2 degrees.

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
- Half field: 60.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.377 | 0.674 | 1.534 / 55.9 | element 1, asphere |
| 2 | 10.087 | 0.468 | air | asphere |
| 3 | infinity | 0.074 | air | stop |
| 4 | -6.809 | 0.241 | 1.669 / 19.5 | element 2, asphere |
| 5 | -16.288 | 0.04 | air | asphere |
| 6 | 6.437 | 0.683 | 1.544 / 56 | element 3, asphere |
| 7 | -0.972 | -0.2 | air | asphere |
| 8 | infinity | 0.24 | air |  |
| 9 | -121.662 | 0.662 | 1.544 / 56 | element 4, asphere |
| 10 | -1.642 | 0.276 | air | asphere |
| 11 | -0.587 | 0.325 | 1.669 / 19.5 | element 5, asphere |
| 12 | -1.044 | 0.287 | air | asphere |
| 13 | 1.073 | 0.3 | 1.66 / 20.4 | element 6, asphere |
| 14 | 0.929 | 0.4 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.319 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5993 | 1.9398E-01 | -1.2499E-01 | 7.9905E-02 | -3.4591E-02 | 9.7709E-03 | -1.5355E-03 | 1.0047E-04 |
| 2 | 86.367 | 4.166E-01 | -8.981E-01 | 3.6554E+00 | -1.0124E+01 | 1.7038E+01 | -1.4766E+01 | 4.909E+00 |
| 4 | -78.745 | -3.5101E-01 | 1.6706E+00 | -3.0538E+01 | 2.6641E+02 | -1.2906E+03 | 3.1693E+03 | -3.3296E+03 |
| 5 | 51.819 | -1.319E-01 | -1.4466E+00 | 7.5809E+00 | -6.1157E+00 | -5.055E+01 | 1.45E+02 | -1.299E+02 |
| 6 | 43.596 | -7.1019E-02 | -1.1054E+00 | 5.9078E+00 | -9.3006E+00 | 2.9644E+00 | 6.0485E+00 | -4.6405E+00 |
| 7 | -0.35952 | 8.7356E-02 | 1.8912E-01 | -2.7339E+00 | 8.9196E+00 | -1.5318E+01 | 1.5975E+01 | -6.8629E+00 |
| 9 | -88.437 | 6.3764E-02 | -8.6371E-02 | -3.4406E-01 | 6.4314E-01 | -1.9612E-01 | -2.1771E-01 | 1.2319E-01 |
| 10 | -1.3418 | -4.6683E-02 | -3.8595E-01 | 2.463E+00 | -5.4965E+00 | 5.4777E+00 | -2.5112E+00 | 4.3721E-01 |
| 11 | -1.6205 | 3.7142E-01 | -1.7434E+00 | 5.6606E+00 | -9.4224E+00 | 8.2432E+00 | -3.6241E+00 | 6.3296E-01 |
| 12 | -0.88484 | 2.4637E-01 | -4.6967E-01 | 7.3178E-01 | -3.9754E-01 | 4.5865E-02 | 2.3847E-02 | -5.7013E-03 |
| 13 | -1.3922 | -6.4745E-01 | 3.647E-01 | -1.0781E+00 | 1.4044E+00 | -7.7629E-01 | 1.9838E-01 | -1.9465E-02 |
| 14 | -0.95905 | -5.5862E-01 | 1.756E-01 | 4.509E-02 | -8.0645E-02 | 3.7678E-02 | -7.9595E-03 | 6.4499E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.63 | mm | 0.045 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.67 | mm | 0.141 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -62.24 | mm | 0.498 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated -61.0903): very weak element (-62), about 2%
  difference is within the rounding of the printed radii and indices.
