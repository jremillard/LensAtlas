# Miniature camera lens, 5 elements, 2.86 mm, f/2.45

- lens: US9411134B1/embodiment-6
- source: US9411134B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.45
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.86 mm at f/2.45, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.098 | air | stop |
| 2 | 1.21 | 0.24 | 1.639 / 23.5 | element 1, asphere |
| 3 | 1.044 | 0.121 | air | asphere |
| 4 | 3.369 | 0.463 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.054 | 0.03 | air | asphere |
| 6 | -3.27 | 0.3 | 1.639 / 23.5 | element 3, asphere |
| 7 | -84.864 | 0.4 | air | asphere |
| 8 | -1.081 | 0.4 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.065 | 0.206 | air | asphere |
| 10 | 0.952 | 0.7 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.339 | 0.6 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.367 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2026 | -2.2329E-02 | -3.4163E-01 | -2.4386E-01 | 7.4018E-01 | -2.3789E+00 | 0 | 0 |
| 3 | -8.2496 | 5.0339E-01 | -2.2293E+00 | 3.9628E+00 | -5.2053E+00 | -2.9064E-02 | 0 | 0 |
| 4 | -7.043 | -1.0545E-01 | -8.8656E-03 | 6.4169E-01 | -1.6611E+00 | 4.8181E-01 | -8.9488E-01 | 0 |
| 5 | -3.9628 | 2.5331E-01 | -3.4842E+00 | 1.3823E+01 | -2.3982E+01 | -5.4091E+00 | 6.8137E+01 | -5.6136E+01 |
| 6 | -1 | 2.5626E-01 | -2.9479E+00 | 9.9041E+00 | -2.0335E+01 | 1.5644E+01 | 0 | 0 |
| 7 | -7.0093 | -3.8942E-01 | 3.0876E-02 | -5.1237E-01 | 1.5851E+00 | -1.3176E+00 | 3.6437E-01 | 1.0927E-01 |
| 8 | -3.0316 | -1.6878E-01 | -5.2483E-01 | 2.0446E+00 | 1.5448E-01 | -4.4204E+00 | 4.328E+00 | -1.3248E+00 |
| 9 | -1.0001 | -5.455E-01 | 1.3281E+00 | -2.2652E+00 | 3.6862E+00 | -3.5712E+00 | 1.7013E+00 | -3.1427E-01 |
| 10 | -7.2672 | -4.1305E-03 | -3.5351E-01 | 5.3205E-01 | -3.8381E-01 | 1.3813E-01 | -1.8889E-02 | -5.8314E-04 |
| 11 | -1.1065 | -1.5373E-01 | -8.1162E-02 | 1.5556E-01 | -1.0249E-01 | 3.5187E-02 | -6.263E-03 | 4.5475E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.22 | mm | 0.218 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.33 | mm | 0.0426 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.84 | mm | 0.0227 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.82 | mm | 0.0306 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
