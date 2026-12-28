# Camera lens, 5 elements, 30.96 mm, f/3.4

- lens: US12287458B2/embodiment-4
- source: US12287458B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.96
- f_number: 3.4
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5 elements
and 10 aspheric surfaces. The focal length is 30.96 mm at f/3.4, with a half field of 12 degrees.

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
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.311 | 3.6 | 1.545 / 56.1 | element 1, asphere |
| 2 | 40.054 | 0.575 | air | asphere |
| 3 | -79.203 | 1.444 | 1.71 / 16 | element 2, asphere |
| 4 | 15.353 | 0.312 | air | asphere |
| 5 | infinity | 0.228 | air | stop |
| 6 | -46.843 | 1.8 | 1.669 / 19.5 | element 3, asphere |
| 7 | -9.073 | 0.521 | air | asphere |
| 8 | 6.494 | 0.835 | 1.66 / 20.4 | element 4, asphere |
| 9 | 4.77 | 0.76 | air | asphere |
| 10 | 4.346 | 0.75 | 1.534 / 56 | element 5, asphere |
| 11 | 4.063 | 10 | air | asphere |
| 12 | infinity | 0.56 | 1.517 / 64.2 |  |
| 13 | infinity | 9.422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.33861 | -7.9368E-06 | -7.0006E-06 | 1.6782E-07 | -1.1316E-08 | 1.7259E-10 | -1.7832E-12 | 0 |
| 2 | -60.859 | -1.442E-04 | 1.2596E-06 | 6.3724E-08 | -5.0164E-08 | 1.7738E-09 | -1.315E-11 | 0 |
| 3 | 49.935 | -2.0954E-03 | 2.338E-04 | -1.661E-05 | 7.3292E-07 | -1.8183E-08 | 1.9861E-10 | 0 |
| 4 | -9.8434 | -3.8754E-03 | 5.1687E-04 | -4.4024E-05 | 2.1907E-06 | -5.5738E-08 | 5.5958E-10 | 0 |
| 6 | -90 | -4.3044E-05 | 2.2341E-04 | -2.3856E-05 | 1.2404E-06 | -2.3119E-08 | -1.9285E-10 | 8.7409E-12 |
| 7 | -26.851 | 4.5081E-04 | 1.6766E-05 | -3.3066E-06 | 5.1567E-07 | -3.5976E-08 | 1.3221E-09 | -2.0349E-11 |
| 8 | -4.4892 | 9.6803E-04 | -1.5263E-04 | 1.7157E-05 | -1.1181E-06 | 3.9403E-08 | -6.7098E-10 | -6.0494E-13 |
| 9 | -9.3447 | 1.9772E-03 | -2.1622E-04 | 2.474E-05 | -2.1064E-06 | 1.0948E-07 | -2.9971E-09 | 2.3619E-11 |
| 10 | -5.7962 | -8.6029E-04 | -2.2009E-04 | 2.1666E-05 | -1.6721E-06 | 9.3365E-08 | -2.7777E-09 | 2.6534E-11 |
| 11 | -2.842 | -2.3943E-03 | 9.0017E-06 | -5.7846E-07 | 2.1317E-07 | -6.6348E-09 | -2.2898E-10 | 1.0614E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.96 | mm | 0.124 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 21.38 | mm | 0.171 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18 | mm | 0.144 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.5 | mm | 0.132 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -33.72 | mm | 0.27 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1548.01 | mm | 12.4 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -1508.68): near-afocal meniscus; printed data too
  coarse for f5=-1548 (calc -1509).
