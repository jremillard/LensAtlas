# Miniature camera lens, 5 elements, 4.683 mm, f/1.6

- lens: US9746643B2/embodiment-3
- source: US9746643B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.683
- f_number: 1.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.683 mm at
f/1.6, with a half field of 38 degrees.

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
- Half field: 38.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.517 | air | stop |
| 2 | 2.566209311 | 0.543 | 1.565 / 58 | element 1, asphere |
| 3 | 7.248293317 | 1.054 | air | asphere |
| 4 | -8.098724094 | 0.989 | 1.565 / 58 | element 2, asphere |
| 5 | -5.448609954 | 0.433 | air | asphere |
| 6 | -1.389451489 | 0.618 | 1.65 / 21.4 | element 3, asphere |
| 7 | -1.690393677 | 0.05 | air | asphere |
| 8 | 7.364239171 | 1.332 | 1.565 / 58 | element 4, asphere |
| 9 | -1.20965837 | 0.05 | air | asphere |
| 10 | 9.732752744 | 0.396 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.913492312 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.981 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.2047317 | 8.350923E-03 | 3.546306E-03 | -2.081995E-03 | 2.673453E-03 | -1.175099E-03 | 2.530313E-04 |
| 3 | 4.976194 | 6.349848E-03 | -3.631254E-03 | 6.230267E-03 | -4.332645E-03 | 1.651672E-03 | -2.432573E-04 |
| 4 | 16.28504 | -3.4908E-02 | 4.748019E-03 | -1.222625E-02 | 3.745389E-03 | 4.951494E-04 | -8.546436E-04 |
| 5 | 2.916522 | -4.21846E-02 | -7.185741E-04 | -7.210672E-04 | -2.84738E-03 | 1.083082E-03 | -8.900342E-05 |
| 6 | -0.4301318 | 5.430834E-03 | 1.721578E-02 | -7.284993E-03 | 5.949785E-04 | 3.737567E-04 | 2.39669E-05 |
| 7 | -0.7389748 | 1.317501E-02 | 1.540447E-04 | 6.35641E-04 | -1.23901E-04 | -1.643699E-05 | 4.496746E-06 |
| 8 | 5.370615 | 2.372978E-04 | -3.997454E-04 | 4.18978E-05 | 6.180707E-06 | -2.407855E-06 | -9.85155E-09 |
| 9 | -8.910096 | 3.116258E-03 | 4.988984E-04 | 4.890759E-05 | 1.817068E-05 | -3.928346E-06 | 1.084529E-07 |
| 10 | -50 | -1.962551E-02 | 6.795314E-04 | -9.492932E-07 | 3.563757E-06 | 4.354574E-06 | -4.27747E-07 |
| 11 | -5.616003 | -1.366378E-02 | 8.067958E-04 | -5.750768E-05 | -1.228612E-06 | 7.217204E-07 | -3.851781E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.68276 | mm | 0.0187 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.727 | mm | 0.0538 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.883 | mm | 0.207 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -63.823 | mm | 0.511 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.942 | mm | 0.0155 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.748 | mm | 0.014 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -62.8555): weak thick meniscus; table n=1.65 gives
  -62.86, printed -63.823; an index at 555 nm gives about -63.5.
