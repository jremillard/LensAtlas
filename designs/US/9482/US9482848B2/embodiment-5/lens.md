# Miniature camera lens, 5 elements, 3.669 mm, f/2

- lens: US9482848B2/embodiment-5
- source: US9482848B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.669
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.669 mm at
f/2, with a half field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.218494 | air | stop |
| 2 | 1.56939 | 0.733314 | 1.535 / 56.3 | element 1, asphere |
| 3 | 5.26564 | 0.194923 | air | asphere |
| 4 | -2.86275 | 0.2 | 1.64 / 23.8 | element 2, asphere |
| 5 | -4.49636 | 0.05 | air | asphere |
| 6 | 2.5358 | 0.268849 | 1.64 / 23.8 | element 3, asphere |
| 7 | 2.52989 | 0.420648 | air | asphere |
| 8 | -7.02583 | 0.65728 | 1.565 / 58 | element 4, asphere |
| 9 | -0.97514 | 0.241117 | air | asphere |
| 10 | -3.46232 | 0.248958 | 1.514 / 56.8 | element 5, asphere |
| 11 | 1.3597 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.622022 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.493501 | 1.82924E-01 | -1.09512E-01 | 8.05614E-03 | 4.46936E-02 | -1.53185E-02 | -2.49485E-02 |
| 3 | 20.866584 | -8.75296E-02 | -1.1967E-01 | -4.6858E-02 | 3.68546E-02 | 7.49997E-02 | -5.8086E-02 |
| 4 | -38.099012 | -6.12999E-02 | -7.19425E-03 | -4.36947E-02 | 2.98782E-02 | 6.8003E-02 | -4.19926E-02 |
| 5 | -35.490591 | 4.79289E-02 | 1.84519E-02 | 4.06689E-02 | -2.26558E-02 | -7.24243E-02 | 2.88184E-02 |
| 6 | -22.977698 | -1.22478E-01 | 2.18862E-02 | -6.01753E-02 | -1.16171E-03 | 2.94108E-02 | -8.99696E-03 |
| 7 | -13.717939 | -9.56961E-02 | -2.73039E-02 | 2.774E-02 | -1.12956E-02 | -2.23347E-02 | 4.38404E-02 |
| 8 | 22.131655 | 4.39987E-02 | 1.26775E-02 | -3.07891E-02 | -3.26946E-03 | 8.69795E-03 | -1.13556E-03 |
| 9 | -4.194096 | -9.30113E-03 | 1.42308E-02 | 8.114E-03 | -8.78969E-05 | -4.33889E-03 | 7.55254E-04 |
| 10 | -50 | -8.62473E-02 | -2.47229E-02 | 3.70766E-03 | 4.7693E-03 | 2.18187E-03 | -2.03594E-03 |
| 11 | -11.209775 | -8.52075E-02 | 1.52465E-02 | -2.33738E-03 | -2.55997E-05 | 4.66714E-05 | -2.44408E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66944 | mm | 0.0147 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.8955 | mm | 0.0312 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.8355 | mm | 0.103 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 100.001 | mm | 0.8 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.92222 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.86063 | mm | 0.0149 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 38 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element3` (calculated 101.245): printed focal lengths are at the 555 nm
  reference wavelength, indices are d-line (100.001 vs 101.25).
