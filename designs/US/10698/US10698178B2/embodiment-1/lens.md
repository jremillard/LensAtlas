# Telephoto lens, 5 elements, 14.46 mm, f/3.45

- lens: US10698178B2/embodiment-1
- source: US10698178B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.46
- f_number: 3.45
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 5 elements and 12 aspheric surfaces. The focal length
is 14.46 mm at f/3.45, with a half field of 9.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.582 / 30.2 | asphere |
| 2 | infinity | 0.013 | air | asphere |
| 3 | infinity | 0.007 | air |  |
| 4 | 2.792 | 2 | 1.534 / 55.9 | element 1, asphere |
| 5 | 54.98 | 0.124 | air | asphere |
| 6 | 11.785 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 7 | 6.083 | 0.377 | air | asphere |
| 8 | -14.758 | 0.2 | 1.614 / 26 | element 3, asphere |
| 9 | 12.189 | 0.093 | air | asphere |
| 10 | infinity | 0.95 | air | stop |
| 11 | -12.748 | 1.5 | 1.68 / 18.4 | element 4, asphere |
| 12 | -8.716 | 0.252 | air | asphere |
| 13 | -83.56 | 0.3 | 1.544 / 56 | element 5, asphere |
| 14 | 8.825 | 0.64 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 5.586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.5522E-03 | -1.0631E-03 | 2.4428E-04 | -3.262E-05 | 5.3387E-07 | 0 | 0 |
| 2 | 0 | 4.639E-03 | -2.3462E-03 | 7.0486E-04 | -1.2252E-04 | 6.4823E-06 | 0 | 0 |
| 4 | 0.352 | 8.5328E-04 | -1.1497E-03 | 4.6409E-04 | -8.0966E-05 | 5.2453E-06 | 0 | 0 |
| 5 | -90 | -1.5862E-02 | 2.3329E-02 | -1.0413E-02 | 2.2164E-03 | -1.2816E-04 | 0 | 0 |
| 6 | 31.121 | -2.778E-02 | 1.6394E-02 | -7.6832E-04 | -5.5651E-03 | 2.4847E-03 | -3.2964E-04 | 0 |
| 7 | 5.655 | -9.1168E-03 | -8.3142E-03 | 9.7412E-03 | -3.8494E-03 | 5.7799E-04 | 0 | 0 |
| 8 | -90 | 2.8954E-02 | -6.9822E-02 | 5.6803E-02 | -2.21E-02 | 3.4327E-03 | -3.3937E-05 | 0 |
| 9 | 0 | 2.4312E-02 | -6.7696E-02 | 5.6468E-02 | -2.8991E-02 | 7.4811E-03 | -7.1257E-04 | 0 |
| 11 | 59.788 | -1.0266E-02 | -7.447E-03 | 6.8951E-03 | -1.1494E-02 | 6.7307E-03 | -1.9844E-03 | 3.1702E-04 |
| 12 | -1 | -5.2067E-02 | 5.3634E-02 | -3.1555E-02 | 8.7652E-03 | -2.3943E-03 | 1.0738E-03 | -1.9956E-04 |
| 13 | 90 | -2.0092E-01 | 1.6506E-01 | -6.2518E-02 | -1.5036E-02 | 2.1579E-02 | -6.8571E-03 | 7.4698E-04 |
| 14 | -75.884 | -1.2836E-01 | 1.1255E-01 | -6.3725E-02 | 1.734E-02 | -2.4803E-05 | -1.0384E-03 | 1.6164E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.46 | mm | 0.0578 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.44 | mm | 0.0435 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.32 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.85 | mm | 0.0868 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.22 | mm | 0.282 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.65 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
