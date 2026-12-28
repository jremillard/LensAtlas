# Miniature camera lens, 6 elements, 4.18 mm, f/1.94

- lens: US10634875B2/example-2
- source: US10634875B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 1.94
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SHARP KABUSHIKI KAISHA from the patent "Imaging lens". It has 6 elements
and 11 aspheric surfaces. The focal length is 4.18 mm at f/1.94, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3332 | air | stop |
| 2 | 1.7028 | 0.6416 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.5246 | 0.0465 | air | asphere |
| 4 | 4.27 | 0.24 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 2.5747 | 0.4002 | air | asphere |
| 6 | 9.7482 | 0.4336 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 12.9117 | 0.4621 | air | asphere |
| 8 | -5.303 | 0.5312 | 1.5443 / 55.86 | element 4, asphere |
| 9 | -1.6788 | 0.1 | air | asphere |
| 10 | 2.9212 | 0.53 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.312 | 0.385 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.7502 | air |  |
| 14 | -5.651 | 0.35 | 1.5348 / 55.66 | element 6, asphere |
| 15 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9455152 | 1.487957E-02 | 3.284125E-02 | -6.34368E-02 | 5.954322E-02 | -2.471966E-02 | -1.335575E-03 | 0 |
| 3 | 0 | -2.985415E-01 | 7.054312E-01 | -9.836895E-01 | 8.729789E-01 | -5.277462E-01 | 1.926073E-01 | -3.241995E-02 |
| 4 | 0 | -3.646561E-01 | 8.657295E-01 | -1.039339E+00 | 7.036872E-01 | -2.204561E-01 | -2.042024E-03 | 1.268775E-02 |
| 5 | -2.445722 | -1.461948E-01 | 5.338783E-01 | -1.120021E+00 | 1.993354E+00 | -2.345707E+00 | 1.563715E+00 | -4.338346E-01 |
| 6 | 0 | -1.356296E-01 | 1.092668E-01 | -4.034649E-01 | 9.18715E-01 | -1.185237E+00 | 8.074177E-01 | -2.138319E-01 |
| 7 | 0 | -1.007042E-01 | 1.142562E-01 | -4.063103E-01 | 6.800028E-01 | -6.153403E-01 | 2.909963E-01 | -5.418651E-02 |
| 8 | 1.741289 | 9.504462E-02 | -8.421107E-02 | 3.577367E-02 | -1.283805E-02 | 3.276015E-03 | -2.831856E-04 | -3.598647E-05 |
| 9 | -8.396204 | -4.156058E-02 | 6.143047E-02 | -6.078007E-02 | 4.097848E-02 | -1.495481E-02 | 2.67656E-03 | -1.882258E-04 |
| 10 | 0 | -1.534997E-01 | 2.438852E-02 | 1.674802E-04 | 1.135067E-03 | -6.489208E-04 | 1.040425E-04 | -5.497836E-06 |
| 11 | -5.144501 | -6.746817E-02 | 1.961E-02 | -4.374128E-03 | 6.12539E-04 | -5.280327E-05 | 2.17753E-06 | 1.77545E-11 |
| 14 | 0 | 1.043931E-02 | 2.985015E-03 | -9.738338E-04 | 1.164532E-04 | -6.542061E-06 | 1.444622E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.43 | mm | 0.0686 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
