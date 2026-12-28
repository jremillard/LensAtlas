# Wide-angle lens, 6 elements, 1.11 mm, f/1.78

- lens: US10698180B2/embodiment-11
- source: US10698180B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 1.78
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal
length is 1.11 mm at f/1.78, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.066 | 1.2 | 1.786 / 43.9 | element 1 |
| 2 | 4.874 | 1.796 | air |  |
| 3 | 18.113 | 0.7 | 1.544 / 55.9 | element 2, asphere |
| 4 | 3.379 | 2.728 | air | asphere |
| 5 | -20.504 | 2.984 | 1.669 / 19.5 | element 3, asphere |
| 6 | -6.719 | 3.988 | air | asphere |
| 7 | infinity | 0.045 | air | stop |
| 8 | 6.578 | 1.151 | 1.614 / 26 | element 4, asphere |
| 9 | -5.118 | 0.977 | air | asphere |
| 10 | 17.825 | 1.035 | 1.669 / 19.5 | element 5, asphere |
| 11 | 2.073 | 0.6 | air | asphere |
| 12 | 3.214 | 3.5 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.076 | 0.125 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 14.111 | 4.3232E-03 | -1.8445E-04 | -3.001E-06 | 8.6146E-08 | 0 |
| 4 | -0.38329 | -5.7896E-03 | 1.2005E-03 | -1.444E-04 | 6.5636E-06 | 0 |
| 5 | 2.4926 | -9.4488E-03 | 4.6293E-04 | 2.5229E-05 | -1.0781E-06 | 0 |
| 6 | -0.43251 | -3.96E-03 | 6.0019E-04 | -3.5634E-05 | 1.9E-06 | 0 |
| 8 | -12.936 | 7.4263E-03 | 1.3408E-03 | -5.8959E-04 | -1.4467E-03 | 0 |
| 9 | 5.1343 | 4.3171E-04 | -2.2639E-03 | 8.0785E-03 | -4.2272E-03 | 0 |
| 10 | -81.571 | -6.9622E-02 | -3.989E-03 | 8.4837E-03 | -2.6766E-03 | 0 |
| 11 | -1.0293 | -7.9857E-02 | 1.6152E-02 | -2.4554E-03 | 8.5171E-05 | 1.0094E-05 |
| 12 | -0.31103 | -4.2299E-03 | -1.5869E-05 | -2.2249E-05 | 1.3724E-05 | -1.7171E-06 |
| 13 | -2.4772 | 6.9274E-03 | -1.5053E-03 | 6.0341E-04 | -5.0372E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.85 | mm | 0.0708 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.77 | mm | 0.0622 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.75 | mm | 0.11 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.87 | mm | 0.039 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
