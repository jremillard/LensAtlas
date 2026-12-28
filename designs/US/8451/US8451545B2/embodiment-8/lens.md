# Miniature camera lens, 5 elements, 4.49 mm, f/2.85

- lens: US8451545B2/embodiment-8
- source: US8451545B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.49
- f_number: 2.85
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.49 mm at f/2.85, with a
half field of 32.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.120513 | 0.514 | 1.548 / 45.7 | element 1, asphere |
| 2 | -6.617692 | 0.05 | air | asphere |
| 3 | infinity | 0.056 | air | stop |
| 4 | -28.901734 | 0.322 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.867103 | 0.571 | air | asphere |
| 6 | 5.937584 | 0.429 | 1.544 / 55.9 | element 3, asphere |
| 7 | -18.979522 | 0.873 | air | asphere |
| 8 | -8.867389 | 0.973 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.724964 | 0.05 | air | asphere |
| 10 | -1.861135 | 0.416 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.894534 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.373 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.709009 | -1.28709E-02 | -1.78431E-02 | 2.85042E-03 | 1.64335E-02 | -2.73584E-02 | -5.97038E-03 |
| 2 | -17.5995 | -4.90738E-02 | 1.0544E-01 | -3.61364E-02 | -1.5618E-01 | 1.38384E-01 | -3.21924E-02 |
| 4 | -50 | -1.5331E-01 | 3.52326E-01 | -3.32274E-01 | 7.31004E-03 | 1.47237E-01 | -4.62316E-02 |
| 5 | 4.44429 | -1.73256E-01 | 2.46889E-01 | -2.61516E-01 | 1.52674E-01 | -7.44427E-02 | 2.34564E-02 |
| 6 | -50 | -7.59628E-02 | 8.74262E-03 | 3.41803E-02 | -4.19148E-02 | 4.02997E-02 | -1.25716E-02 |
| 7 | 20 | -9.27772E-02 | 2.61856E-02 | -1.15699E-02 | 1.12377E-02 | 1.74124E-03 | -1.53778E-04 |
| 8 | -2.76431 | -9.25152E-02 | 1.82507E-02 | -2.46724E-02 | 7.16742E-04 | 2.76746E-03 | -2.72596E-04 |
| 9 | -4.67299 | -8.15721E-02 | 2.64045E-02 | -1.45054E-02 | 6.83661E-04 | 5.65811E-04 | 4.14326E-05 |
| 10 | -15.8711 | -6.30754E-02 | 4.17828E-03 | 1.98755E-03 | -1.95861E-04 | 1.05854E-05 | -9.30753E-07 |
| 11 | -9.19139 | -3.49447E-02 | 6.33295E-03 | -9.16376E-04 | 1.47506E-05 | 6.01923E-06 | -2.45432E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.49 | mm | 0.018 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.1 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.36 | mm | 0.0669 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.39 | mm | 0.0111 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.07 | mm | 0.00856 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
