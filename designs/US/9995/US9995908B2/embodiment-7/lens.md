# Miniature camera lens, 4 elements, 3.26 mm, f/2.05

- lens: US9995908B2/embodiment-7
- source: US9995908B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 2.05
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.26 mm at f/2.05, with a half field of 40.6 degrees.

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
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.193 | air | stop |
| 2 | 1.552 | 0.715 | 1.534 / 55.9 | element 1, asphere |
| 3 | 12.07 | 0.387 | air | asphere |
| 4 | -2.701 | 0.267 | 1.671 / 19.5 | element 2, asphere |
| 5 | 12.5 | 0.157 | air | asphere |
| 6 | 2.746 | 0.58 | 1.559 / 40.4 | element 3, asphere |
| 7 | -3.051 | 0.451 | air | asphere |
| 8 | 1.992 | 0.522 | 1.559 / 40.4 | element 4, asphere |
| 9 | 1.031 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.119 | -1.673E-02 | 3.4265E-01 | -1.4889E+00 | 3.0139E+00 | -3.0526E+00 | 1.158E+00 | 0 |
| 3 | 78.171 | -1.6043E-01 | 3.0868E-01 | -1.3541E+00 | 2.2493E+00 | -1.8168E+00 | 5.6804E-01 | 0 |
| 4 | -54.957 | -8.2975E-01 | 1.5447E+00 | -3.1442E+00 | 5.3245E+00 | -4.4749E+00 | 1.3985E+00 | 0 |
| 5 | -80.066 | -5.2625E-01 | 3.6393E-01 | 5.8995E-01 | -1.4801E+00 | 1.6268E+00 | -6.4645E-01 | 0 |
| 6 | -4.4646 | -7.2762E-02 | -2.5761E-01 | 5.9281E-01 | -5.9373E-01 | 3.1733E-01 | -8.8854E-02 | 1.0331E-02 |
| 7 | -2.5232 | 1.5242E-01 | -3.6839E-01 | 4.5389E-01 | -2.9315E-01 | 1.0537E-01 | -2.026E-02 | 1.6129E-03 |
| 8 | -0.92428 | -3.5343E-01 | 1.77E-02 | 1.0725E-01 | -5.6182E-02 | 1.2915E-02 | -1.4538E-03 | 6.498E-05 |
| 9 | -3.5709 | -1.8758E-01 | 7.9818E-02 | -2.1894E-02 | 2.7839E-03 | 1.1703E-04 | -6.2692E-05 | 4.1177E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.26 | mm | 0.0261 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.75 | mm | 0.038 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
