# Wide-angle lens, 6 elements, 1.068 mm, f/2.8

- lens: US9638889B2/embodiment-3
- source: US9638889B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.068
- f_number: 2.8
- half_field_deg: 90.35
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 6
elements and 10 aspheric surfaces. The focal length is 1.068 mm at f/2.8, with a half field of 90.35
degrees.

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
- Half field: 90.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.597 | 1.502 | 1.583 / 59.4 | element 1 |
| 2 | 3.821 | 2.098 | air |  |
| 3 | -9.106 | 1.023 | 1.535 / 55.7 | element 2, asphere |
| 4 | 1.212 | 0.329 | air | asphere |
| 5 | 1.818 | 1.462 | 1.636 / 23.9 | element 3, asphere |
| 6 | -6.979 | 0.469 | air | asphere |
| 7 | infinity | 0.499 | air | stop |
| 8 | 2.595 | 0.747 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.503 | 0.254 | air | asphere |
| 10 | 1.314 | 0.827 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.107 | 0.251 | air | asphere |
| 12 | 9.07 | 0.361 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.605 | 0.255 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.529 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -19.819 | 4.6415E-05 | -1.3334E-04 | -3.8455E-06 | 4.0195E-06 | -2.1427E-07 |
| 4 | -0.53335 | -5.9861E-02 | -2.2449E-02 | 1.1656E-03 | 1.1429E-03 | -4.0696E-04 |
| 5 | -0.033057 | -1.3981E-02 | -1.2778E-02 | -2.2626E-03 | 1.0448E-03 | -1.7308E-04 |
| 6 | -19.042 | 6.9144E-02 | -9.8242E-02 | 1.2128E-01 | -7.6861E-02 | 1.8096E-02 |
| 8 | -33.306 | 3.0698E-02 | -7.9512E-03 | -8.5601E-03 | 1.7832E-03 | -6.2233E-05 |
| 9 | -75.252 | -1.2509E-01 | -1.9026E-02 | -8.5583E-03 | 9.8157E-04 | -6.2233E-05 |
| 10 | -31.995 | -7.5992E-02 | -1.3853E-02 | -1.836E-02 | -5.1216E-03 | -6.2233E-05 |
| 11 | -1.5256 | 2.5146E-02 | 6.1938E-03 | 2.5435E-03 | -2.9201E-04 | -6.2233E-05 |
| 12 | 9.6844 | -2.1231E-02 | -6.746E-03 | 8.9E-04 | -1.8957E-04 | 7.8409E-05 |
| 13 | -1.8379 | -1.7094E-01 | 4.1269E-02 | -2.2677E-03 | -5.5572E-04 | 6.2233E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0677 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
