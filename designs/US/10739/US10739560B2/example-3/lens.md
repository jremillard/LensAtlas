# Wide-angle lens, 6 elements, 2.69 mm, f/1.82

- lens: US10739560B2/example-3
- source: US10739560B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 1.82
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 2.69 mm at f/1.82, with a half field of 49.9 degrees.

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
- Half field: 49.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.5289 | 0.4208 | 1.6142 / 25.577 | element 1, asphere |
| 2 | -2.582 | 0.02 | air | asphere |
| 3 | 1.3537 | 0.2648 | 1.6607 / 20.365 | element 2, asphere |
| 4 | 1.03 | 0.2277 | air | asphere |
| 5 | infinity | 0.1261 | air | stop |
| 6 | 3.4084 | 0.6237 | 1.5348 / 55.664 | element 3, asphere |
| 7 | -1.8963 | 0.3969 | air | asphere |
| 8 | -1.108 | 0.3 | 1.6607 / 20.365 | element 4, asphere |
| 9 | -2.2929 | 0.0215 | air | asphere |
| 10 | -1.3959 | 0.3849 | 1.5163 / 58.421 | element 5, asphere |
| 11 | -1.5929 | 0.02 | air | asphere |
| 12 | 1.0301 | 0.8811 | 1.5348 / 55.664 | element 6, asphere |
| 13 | 1.3471 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.198 |  |
| 15 | infinity | 0.5958 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.767867E-01 | -1.736935E-01 | 1.718513E-01 | -1.194623E-01 | 5.259858E-02 | -1.300566E-02 | 1.362416E-03 |
| 2 | -1 | 3.357545E-01 | -4.913865E-01 | 6.464306E-01 | -5.929907E-01 | 3.435122E-01 | -1.122969E-01 | 1.571463E-02 |
| 3 | 0 | -2.999942E-01 | 5.099147E-01 | -1.920762E+00 | 4.271614E+00 | -5.635129E+00 | 4.053875E+00 | -1.201422E+00 |
| 4 | 0 | -7.335992E-01 | 2.436469E+00 | -1.148353E+01 | 3.809621E+01 | -7.802054E+01 | 8.737067E+01 | -3.961802E+01 |
| 6 | 0 | -1.556505E-02 | -1.207468E-01 | 4.999901E-01 | -2.189721E+00 | 4.485661E+00 | -5.49283E+00 | 3.251532E+00 |
| 7 | 0.3056868 | -1.776825E-01 | 1.662706E-01 | -5.626883E-01 | 1.492138E-01 | 1.748822E+00 | -3.304127E+00 | 1.898396E+00 |
| 8 | 0 | -8.554883E-01 | 2.507261E+00 | -4.475403E+00 | 5.896195E+00 | -4.14282E+00 | 1.415485E+00 | -1.821261E-01 |
| 9 | -13.4332 | -9.957579E-01 | 3.378474E+00 | -7.654879E+00 | 1.050514E+01 | -8.404342E+00 | 3.704254E+00 | -6.958314E-01 |
| 10 | 0 | 8.069601E-01 | -7.965785E-01 | -1.115848E-02 | 8.641389E-01 | -9.533548E-01 | 4.575786E-01 | -8.181535E-02 |
| 11 | 0 | 3.879057E-02 | 2.187401E-01 | -9.400703E-02 | -1.916973E-01 | 2.296693E-01 | -9.245063E-02 | 1.315855E-02 |
| 12 | -8.766421 | -1.380973E-01 | 2.347262E-02 | 1.550108E-02 | -8.545558E-03 | 1.871797E-03 | -2.058015E-04 | 9.506637E-06 |
| 13 | -0.7479152 | -2.51671E-01 | 1.057362E-01 | -3.838012E-02 | 9.397965E-03 | -1.456235E-03 | 1.278177E-04 | -4.914545E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.9 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
