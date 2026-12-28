# Miniature camera lens, 4 elements, 3.3 mm, f/2.06

- lens: US9995908B2/embodiment-10
- source: US9995908B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.06
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.3 mm at f/2.06, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.186 | air | stop |
| 2 | 1.597 | 0.663 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.133 | 0.428 | air | asphere |
| 4 | -1.862 | 0.31 | 1.671 / 19.5 | element 2, asphere |
| 5 | -5.147 | 0.225 | air | asphere |
| 6 | 2.017 | 0.482 | 1.518 / 63.5 | element 3, asphere |
| 7 | -78.183 | 0.498 | air | asphere |
| 8 | 1.643 | 0.476 | 1.534 / 55.9 | element 4, asphere |
| 9 | 0.994 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4132 | -2.5694E-02 | 3.9873E-01 | -1.6054E+00 | 3.0865E+00 | -3.0459E+00 | 1.1559E+00 | 0 |
| 3 | 73.692 | -1.3242E-01 | 2.5113E-01 | -1.2471E+00 | 2.2169E+00 | -1.8449E+00 | 5.6725E-01 | 0 |
| 4 | -24.285 | -7.9968E-01 | 1.5667E+00 | -3.1121E+00 | 5.3131E+00 | -4.5053E+00 | 1.4006E+00 | 0 |
| 5 | -64.822 | -4.808E-01 | 3.3943E-01 | 6.1573E-01 | -1.4923E+00 | 1.6325E+00 | -6.4806E-01 | 0 |
| 6 | -7.1048 | -8.7255E-02 | -2.5778E-01 | 5.9227E-01 | -5.8806E-01 | 3.1527E-01 | -8.9618E-02 | 1.0626E-02 |
| 7 | 90 | 5.9281E-02 | -3.6165E-01 | 4.6065E-01 | -2.931E-01 | 1.0512E-01 | -2.04E-02 | 1.647E-03 |
| 8 | -2.583 | -3.5911E-01 | 2.3327E-02 | 1.0746E-01 | -5.6385E-02 | 1.2918E-02 | -1.4529E-03 | 6.5258E-05 |
| 9 | -3.2962 | -2.1478E-01 | 9.1367E-02 | -2.3265E-02 | 2.7006E-03 | 1.3831E-04 | -6.2175E-05 | 3.9562E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.33 | mm | 0.0506 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
