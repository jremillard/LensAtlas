# Wide-angle lens, 6 elements, 3.67 mm, f/2.45

- lens: US9557534B1/embodiment-7
- source: US9557534B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.45
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.67 mm at f/2.45, with a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.967 | 0.564 | 1.514 / 56.8 | element 1, asphere |
| 2 | 1.609 | 1.816 | air | asphere |
| 3 | -96.218 | 1.733 | 1.639 / 23.5 | element 2, asphere |
| 4 | 89.18 | 0.284 | air | asphere |
| 5 | infinity | -0.141 | air | stop |
| 6 | 2.075 | 1.307 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.434 | 0.104 | air | asphere |
| 8 | 127.026 | 0.333 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.407 | 0.576 | air | asphere |
| 10 | 333.926 | 0.853 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.382 | 1.384 | air | asphere |
| 12 | -4.218 | 0.734 | 1.544 / 55.9 | element 6, asphere |
| 13 | 8.273 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.37555 | -6.0623E-03 | -8.2407E-04 | 5.2868E-05 | 6.3975E-08 | 0 | 0 | 0 |
| 2 | -0.73758 | 5.3221E-03 | -1.6332E-03 | 4.2464E-04 | -2.3458E-05 | -2.9359E-05 | 0 | 0 |
| 3 | -90 | -8.3103E-03 | -3.8337E-04 | -1.3606E-03 | 2.7192E-04 | -4.8561E-06 | 0 | 0 |
| 4 | 90 | -3.8363E-02 | 2.5511E-02 | -1.3907E-02 | 4.5655E-03 | -8.3979E-05 | 0 | 0 |
| 6 | -1.7584 | -1.2807E-02 | 3.5884E-02 | -2.8443E-02 | 1.4254E-02 | -3.3714E-03 | 0 | 0 |
| 7 | -0.95627 | 3.2743E-02 | -2.4595E-02 | 2.0389E-03 | 1.3745E-03 | -4.3745E-04 | 0 | 0 |
| 8 | 90 | -1.3462E-01 | 1.1078E-01 | -1.3091E-01 | 9.0779E-02 | -3.8213E-02 | 7.5595E-03 | 0 |
| 9 | -14.154 | -3.7487E-02 | 4.6688E-02 | -3.69E-02 | 2.0543E-02 | -6.7242E-03 | 1.0546E-03 | 0 |
| 10 | -84.057 | -3.5921E-02 | 1.2054E-02 | -8.8234E-03 | 3.046E-03 | -3.4352E-04 | -3.4722E-05 | 0 |
| 11 | 2.1494 | -2.0335E-02 | 1.1999E-02 | -1.1353E-02 | 6.6422E-03 | -2.0892E-03 | 3.0521E-04 | 0 |
| 12 | 0.85455 | -5.5682E-02 | 5.2096E-03 | 1.3181E-03 | -7.1679E-04 | 2.2796E-04 | -3.1358E-05 | 1.5042E-06 |
| 13 | -57.47 | -4.1161E-03 | -6.5013E-03 | 2.63E-03 | -5.8095E-04 | 7.1737E-05 | -4.6588E-06 | 1.2516E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.96 | mm | 0.0637 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -72.17 | mm | 0.577 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.84 | mm | 0.0307 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.16 | mm | 0.0493 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.03 | mm | 0.0402 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
