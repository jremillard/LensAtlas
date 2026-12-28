# Wide-angle lens, 5 elements, 2.18 mm, f/2.22

- lens: US10571660B2/embodiment-2
- source: US10571660B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.22
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
2.18 mm at f/2.22, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.14 | 0.259 | 1.545 / 56 | element 1, asphere |
| 2 | 19.526 | -0.019 | air | asphere |
| 3 | infinity | 0.271 | air | stop |
| 4 | -12.963 | 0.465 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.438 | 0.374 | air | asphere |
| 6 | -0.395 | 0.25 | 1.669 / 19.5 | element 3, asphere |
| 7 | -0.556 | 0.03 | air | asphere |
| 8 | 1.202 | 0.25 | 1.669 / 19.5 | element 4, asphere |
| 9 | 0.627 | 0.03 | air | asphere |
| 10 | 0.615 | 0.527 | 1.544 / 56 | element 5, asphere |
| 11 | 1.77 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.0193 | -3.5029E-01 | 2.4744E+00 | -3.3806E+01 | 2.162E+02 | -7.8419E+02 | 1.4684E+03 | -1.1088E+03 |
| 2 | -55.328 | -2.1963E-01 | -4.875E+00 | 5.8692E+01 | -4.3839E+02 | 1.8034E+03 | -3.8245E+03 | 3.2696E+03 |
| 4 | -68.97 | -3.753E-01 | -2.1201E+00 | 1.5606E+01 | -8.5416E+01 | 2.1146E+02 | -2.1981E+02 | 7.9455E+01 |
| 5 | -18.357 | -1.1565E+00 | 1.8765E+00 | -5.2548E+00 | 5.6102E+00 | 5.501E-01 | -3.5654E+00 | 1.2957E+00 |
| 6 | -2.0656 | -1.6136E+00 | 4.8876E+00 | -9.8214E+00 | 1.313E+01 | -9.3042E+00 | 3.0607E+00 | -3.6331E-01 |
| 7 | -1.848 | -3.8343E-01 | 3.7815E-01 | 1.0296E+00 | -2.0284E+00 | 7.0802E-01 | 4.4603E-01 | -1.1045E-01 |
| 8 | -1.5852 | -4.4949E-01 | 7.1821E-01 | -1.2837E+00 | 1.4665E+00 | -1.0333E+00 | 3.6909E-01 | -4.7929E-02 |
| 9 | -5.302 | -7.2293E-02 | -1.3331E-01 | 1.5301E-01 | -9.8596E-02 | 3.3217E-02 | -5.0713E-03 | 2.6498E-04 |
| 10 | -4.8161 | -7.8658E-02 | -1.2854E-01 | 1.8751E-01 | -1.0365E-01 | 2.8523E-02 | -3.8485E-03 | 2.0051E-04 |
| 11 | -7.7491 | -4.9399E-02 | 9.1664E-03 | 8.9257E-03 | -6.468E-03 | 1.5494E-03 | -1.6927E-04 | 7.3464E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.43 | mm | 0.0434 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.37 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
