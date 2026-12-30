# Miniature camera lens, 7 elements, 1.152 mm, f/2.22

- lens: US11614600B2/table-2
- source: US11614600B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.152
- f_number: 2.22
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly
including seven lenses of -+++-+ refractive powers, and electronic device comprising same". It has 7
elements and 12 aspheric surfaces. The focal length is 1.152 mm at f/2.22, with a half field of 62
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
- F-number 2.22 (focal length divided by entrance pupil diameter).
- Half field: 62 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.60439 | 1 | 1.516798 / 64.1983 | element 1 |
| 2 | 7.96451 | 0.5 | air |  |
| 3 | 18.93663 | 0.4 | 1.544100 / 56.0900 | element 2, asphere |
| 4 | 0.76844 | 0.540597 | air | asphere |
| 5 | 1.94023 | 0.676934 | 1.651000 / 21.4900 | element 3, asphere |
| 6 | 3.20119 | 0.207538 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.83917 | 0.539072 | 1.544100 / 56.0900 | element 4, asphere |
| 9 | -1.22057 | 0.1 | air | asphere |
| 10 | 4.13728 | 0.858031 | 1.544100 / 56.0900 | element 5, asphere |
| 11 | -1.01852 | 0.05 | air | asphere |
| 12 | -0.55891 | 0.4 | 1.651000 / 21.4900 | element 6, asphere |
| 13 | -1.24635 | 0.055216 | air | asphere |
| 14 | 0.89960 | 0.378274 | 1.544100 / 56.0900 | element 7, asphere |
| 15 | 1.05988 | 0.269153 | air | asphere |
| 16 | infinity | 0.11 | 1.516798 / 64.1983 | filter or cover glass |
| 17 | infinity | 0.657505 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -7.77121 | 3.04994E-03 | -2.36768E-04 | 8.48496E-05 | 3.97499E-05 | -2.65948E-06 | -2.82817E-06 | 3.69432E-07 |
| 4 | -0.536515 | -1.87893E-01 | 9.16876E-02 | -1.86667E-01 | -2.0171E-01 | 3.11568E-01 | 8.673E-02 | -2.15871E-01 |
| 5 | -29.953666 | 3.43433E-01 | -1.03342E+00 | 1.44595E+00 | -1.09908E+00 | 5.0037E-02 | 1.91012E-01 | 6.70344E-02 |
| 6 | 26.998344 | 3.66008E-02 | -3.39967E-01 | 9.84382E-01 | -3.43266E+00 | -2.77134E-11 | -2.54484E-12 | -2.57489E-13 |
| 8 | -10.386961 | 1.18698E-01 | -3.33839E-01 | 1.0427E+00 | -1.1234E+00 | 2.20196E-10 | 6.14282E-12 | 8.35866E-13 |
| 9 | 0.392414 | 1.08489E-01 | 4.57168E-02 | -3.925E-01 | 6.13981E-01 | -1.63502E-07 | -2.59908E-08 | -4.81175E-09 |
| 10 | 14.720635 | -1.45943E-02 | -1.13583E-01 | 9.31483E-02 | -3.97624E-02 | -9.80229E-02 | 2.35361E-02 | -1.55101E-02 |
| 11 | -0.461798 | 1.23476E-01 | 2.47721E-02 | -1.73538E-02 | -1.01445E-01 | 2.40951E-02 | 5.50832E-03 | -4.34572E-03 |
| 12 | -3.37473 | 2.31415E-01 | -3.87079E-01 | 2.72841E-01 | -2.0007E-01 | -4.25827E-02 | 5.75821E-02 | -3.68409E-03 |
| 13 | -7.92389 | 3.50389E-01 | -2.59872E-01 | 7.66211E-02 | -3.64833E-03 | -2.37555E-03 | -1.01668E-03 | 6.39924E-04 |
| 14 | -3.244377 | -1.54598E-01 | -4.67801E-02 | 1.66654E-05 | 7.37235E-03 | 2.23811E-03 | 4.56626E-04 | -3.63053E-04 |
| 15 | -1.380836 | -2.08987E-01 | 2.36098E-02 | 8.55188E-03 | -2.52866E-03 | -1.06503E-03 | -1.3413E-04 | 1.53325E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.152 | mm | 0.00461 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
