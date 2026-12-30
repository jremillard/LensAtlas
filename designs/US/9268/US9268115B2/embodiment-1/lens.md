# Miniature camera lens, 4 elements, 3.905 mm, f/2.4

- lens: US9268115B2/embodiment-1
- source: US9268115B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.905
- f_number: 2.4
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.905 mm at f/2.4, with a half field of 36.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.07 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... + C14 r¹⁴ in mm at the
  design wavelength of 546.07 nm, first order. A negative C2 focuses. The patent prints B2 to B14 in
  waves; the C here are B times 0.00054607 mm.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.575 | 0.7 | 1.5369 / 56.1 | element 1, asphere |
| 2 | -6.2059 | 0.0394 | air | asphere |
| 3 | -9.366 | 0.4419 | 1.61988 / 25.4 | element 2, asphere |
| 4 | 3.6306 | 0.6077 | air | asphere |
| 5 | -2.347 | 0.9602 | 1.54647 / 55.8 | element 3, asphere |
| 6 | -0.742 | 0.0682 | air | asphere |
| 7 | -31 | 0.4349 | 1.5369 / 56.1 | element 4, asphere |
| 8 | 0.8712 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.51872 / 64 |  |
| 10 | infinity | 0.7076 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.0322 | 1.5537E-01 | -1.3886E-01 | 1.5429E-01 | -1.5617E-01 | 0 | 0 | 0 |
| 2 | 0 | 1.501E-01 | -5.1353E-01 | 2.7025E-01 | 0 | 0 | 0 | 0 |
| 3 | 25.754 | 2.0551E-01 | -4.7012E-01 | 1.5736E-01 | 1.4987E-01 | 1.6844E-02 | 0 | 0 |
| 4 | -0.46191 | 1.2878E-01 | -9.2016E-02 | 1.2306E-01 | -1.7668E-01 | 1.5738E-01 | 0 | 0 |
| 5 | 4.9274 | -2.953E-02 | -3.1755E-02 | 8.0141E-01 | -2.4276E+00 | 2.7718E+00 | -1.0642E+00 | -6.3964E-02 |
| 6 | -4.3207 | -2.5991E-01 | 2.7078E-01 | -2.4949E-01 | 1.1441E-01 | -9.1844E-03 | -1.2703E-02 | 3.2086E-03 |
| 7 | 0 | -1.28E-01 | 5.2785E-02 | -1.0838E-02 | 9.1658E-04 | 0 | 0 | 0 |
| 8 | -8.0394 | -1.0743E-01 | 5.0631E-02 | -1.9469E-02 | 4.8916E-03 | -8.1099E-04 | 8.1033E-05 | -3.9354E-06 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 5 | 2.56391E-04 | -3.02763E-02 | 6.53919E-02 | 1.73366E-01 | -8.23747E-01 | 1.06538E+00 | -4.62101E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.905 | mm | 0.0156 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the unit is not printed. B2 in waves of 546 nm gives the printed f/f_d of all
  embodiments, for example 0.045 in embodiment 2.
- Index line: the text names the e line for the Abbe numbers, and 1.51872 is BK7 at the e line.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
