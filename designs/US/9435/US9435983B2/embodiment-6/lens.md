# Miniature camera lens, 6 elements, 3.56 mm, f/1.5

- lens: US9435983B2/embodiment-6
- source: US9435983B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 1.5
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.56 mm at f/1.5, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.348 | air | stop |
| 2 | 2.026 | 0.668 | 1.544 / 55.9 | element 1, asphere |
| 3 | -313.924 | 0.085 | air | asphere |
| 4 | 2.449 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.523 | 0.335 | air | asphere |
| 6 | 4.804 | 0.735 | 1.544 / 55.9 | element 3, asphere |
| 7 | 44.763 | 0.2 | air | asphere |
| 8 | -2.853 | 0.3 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.722 | 0.03 | air | asphere |
| 10 | 4.8 | 0.82 | 1.53 / 55.8 | element 5, asphere |
| 11 | -23.385 | 0.284 | air | asphere |
| 12 | 1.895 | 0.373 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.99 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.025231 | -2.1697E-03 | -1.5564E-02 | 4.8537E-02 | -7.0191E-02 | 4.9244E-02 | -1.4568E-02 | 0 |
| 3 | -90 | -1.2879E-01 | 3.6044E-01 | -4.9037E-01 | 3.7513E-01 | -1.6061E-01 | 2.7724E-02 | 0 |
| 4 | -34.012 | -1.5996E-01 | 4.2046E-01 | -5.2503E-01 | 3.6553E-01 | -1.5567E-01 | 3.0825E-02 | 0 |
| 5 | -14.671 | 1.0139E-01 | -2.4722E-01 | 5.1516E-01 | -5.7294E-01 | 3.0735E-01 | -6.248E-02 | -4.9113E-05 |
| 6 | -88.482 | -1.2058E-02 | -3.2009E-02 | 3.3267E-02 | -3.6492E-02 | 3.8758E-02 | -1.115E-02 | 0 |
| 7 | 90 | -1.6019E-01 | 1.3916E-01 | -1.259E-01 | -1.159E-01 | 3.1538E-01 | -2.0246E-01 | 4.3038E-02 |
| 8 | 0.50059 | -6.0561E-02 | 2.345E-01 | -4.1468E-01 | 3.9908E-01 | -1.7443E-01 | 2.7579E-02 | -1.6343E-04 |
| 9 | -21.742 | -1.3974E-01 | 2.6777E-01 | -3.0719E-01 | 2.1794E-01 | -7.9814E-02 | 1.1768E-02 | -1.3763E-04 |
| 10 | 4.8351 | -2.7219E-02 | 2.8366E-02 | -7.9098E-02 | 5.4081E-02 | -1.7458E-02 | 2.0646E-03 | 0 |
| 11 | -90 | -7.5015E-03 | 2.2581E-02 | -2.6483E-02 | 1.0544E-02 | -1.8774E-03 | 1.1865E-04 | 0 |
| 12 | -6.1873 | -3.5794E-01 | 1.8315E-01 | -5.8871E-02 | 1.3707E-02 | -2.2449E-03 | 2.329E-04 | -1.1228E-05 |
| 13 | -3.1781 | -2.3224E-01 | 1.5911E-01 | -7.5174E-02 | 2.2763E-02 | -4.1782E-03 | 4.1536E-04 | -1.6933E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.83 | mm | 0.0786 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 47.91 | mm | 0.383 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.59 | mm | 0.0607 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
