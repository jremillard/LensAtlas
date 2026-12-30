# Miniature camera lens, 4 elements, 3.31 mm, f/2.45

- lens: US7813057B2/embodiment-3
- source: US7813057B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- f_number: 2.45
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for taking
image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.31 mm at f/2.45, with a half
field of 34 degrees.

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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.29077 | 0.562 | 1.544 / 56.1 | element 1, asphere |
| 2 | 5.9809 | 0.048 | air | asphere |
| 3 | infinity | 0.507 | air | stop |
| 4 | -1.43522 | 0.344 | 1.632 / 23.4 | element 2, asphere |
| 5 | -2.16389 | 0.309 | air | asphere |
| 6 | 1.76201 | 0.372 | 1.544 / 56.1 | element 3, asphere |
| 7 | 1.54444 | 0.271 | air | asphere |
| 8 | 1.25321 | 0.482 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.17334 | 0.2 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 0.474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.3745 | 1.89816E-01 | -1.37891E-01 | 1.71544E-01 | -1.80074E-01 | -6.60094E-02 | 0 |
| 2 | -67.5926 | -1.35367E-02 | -7.83622E-02 | -2.13284E-01 | 1.47256E-01 | 0 | 0 |
| 4 | 2.71824 | -1.37477E-01 | 5.23756E-01 | -7.55989E-01 | 1.8242E+00 | 0 | 0 |
| 5 | 4.52769 | -2.05949E-01 | 4.44448E-01 | -2.58272E-01 | 4.31755E-01 | 0 | 0 |
| 6 | -4.13081 | -1.73171E-01 | 7.34159E-02 | -3.77955E-02 | 6.24241E-03 | 0 | 0 |
| 7 | -12.9561 | -3.79245E-03 | -4.69829E-02 | 2.29643E-02 | -1.00581E-02 | 2.45555E-03 | -3.13819E-04 |
| 8 | -1.82404 | -5.9359E-01 | 5.75712E-01 | -3.56794E-01 | 1.20361E-01 | -1.98263E-02 | 1.25188E-03 |
| 9 | -3.6196 | -3.19459E-01 | 2.39775E-01 | -1.19836E-01 | 3.05028E-02 | -3.73899E-03 | 1.90911E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
