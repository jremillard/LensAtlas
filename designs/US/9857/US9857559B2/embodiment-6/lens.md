# Miniature camera lens, 6 elements, 5.15 mm, f/2.5

- lens: US9857559B2/embodiment-6
- source: US9857559B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.5
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.15 mm at f/2.5, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.336 | air | stop |
| 2 | 1.644 | 0.634 | 1.53 / 55.8 | element 1, asphere |
| 3 | -34.117 | 0.057 | air | asphere |
| 4 | -64.185 | 0.23 | 1.614 / 25.6 | element 2, asphere |
| 5 | 3.188 | 0.315 | air | asphere |
| 6 | 4.626 | 0.503 | 1.53 / 55.8 | element 3, asphere |
| 7 | 10.109 | 0.703 | air | asphere |
| 8 | -2.203 | 0.352 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.397 | 0.02 | air | asphere |
| 10 | 1.806 | 0.391 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.712 | 0.891 | air | asphere |
| 12 | -1.837 | 0.33 | 1.53 / 55.8 | element 6, asphere |
| 13 | -3.854 | 0.3 | air | asphere |
| 14 | infinity | 0.26 | 1.517 / 64.2 |  |
| 15 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.12654 | -2.4927E-03 | -1.8464E-02 | 4.5709E-02 | -8.714E-02 | 7.6571E-02 | -3.355E-02 |
| 3 | -1 | -8.6248E-02 | 1.3957E-01 | -4.7487E-02 | -1.6203E-01 | 1.8948E-01 | -6.6977E-02 |
| 4 | -50 | -1.7159E-01 | 3.616E-01 | -2.9257E-01 | 2.7957E-04 | 1.6079E-01 | -6.8773E-02 |
| 5 | -19.659 | -6.9235E-02 | 2.2052E-01 | -1.9288E-01 | 7.5139E-02 | 3.7867E-02 | -9.7848E-03 |
| 6 | -10 | -1.1597E-01 | 1.1107E-02 | -6.7357E-03 | 4.2751E-02 | -5.9113E-02 | 4.2349E-02 |
| 7 | -28.463 | -7.1597E-02 | -4.8755E-02 | 2.4864E-02 | 1.5568E-03 | -1.5567E-02 | 9.6223E-03 |
| 8 | -0.70155 | 2.2368E-01 | -4.6445E-01 | 4.5149E-01 | -3.6106E-01 | 1.3584E-01 | -1.7714E-02 |
| 9 | 0.51647 | 1.0506E-01 | -1.7474E-01 | 1.3238E-01 | -8.628E-02 | 2.9434E-02 | -2.7244E-03 |
| 10 | -6.771 | -2.1298E-01 | 8.5405E-02 | -4.0498E-02 | 1.5625E-02 | -5.4203E-03 | -7.2865E-04 |
| 11 | -7.6443 | -8.8842E-02 | 9.3693E-03 | 3.1194E-02 | -1.9359E-02 | 4.4252E-03 | -2.9371E-04 |
| 12 | -2.9201 | -6.0816E-02 | 2.2988E-02 | -1.5438E-03 | 2.2878E-04 | 4.4273E-05 | 4.4629E-07 |
| 13 | 0.33329 | -4.1518E-02 | 1.4491E-02 | -4.0663E-03 | 1.0786E-04 | -1.6217E-05 | 7.5068E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.6 | mm | 0.125 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -146.24 | mm | 1.17 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 139.42 | mm | 1.12 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.02 | mm | 0.0562 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 140.76): very weak lens (139.42), the rounded radii
  and index give 140.76.
