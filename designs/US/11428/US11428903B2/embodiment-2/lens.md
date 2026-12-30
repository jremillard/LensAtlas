# Miniature camera lens, 6 elements, 4.057 mm, f/1.84

- lens: US11428903B2/embodiment-2
- source: US11428903B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.057
- f_number: 1.84
- half_field_deg: 37.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.057 mm at f/1.84, with a half field
of 37.18 degrees.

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
- Half field: 37.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.401 | air | stop in the patent, stop |
| 2 | 2 | 0.337 | 1.5462 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 2.536 | 0.07 | air | 2 in the patent, asphere |
| 4 | 2.82 | 0.461 | 1.6682 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 1.405 | 0.136 | air | 4 in the patent, asphere |
| 6 | 3.064 | 0.122 | 1.5462 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 3.02 | 0.014 | air | 6 in the patent, asphere |
| 8 | 2.596 | 0.29 | 1.6682 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -25.312 | -0.009 | air | 8 in the patent, asphere |
| 10 | 8.33 | 0.306 | 1.5462 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -3.512 | 1.865 | air | 10 in the patent, asphere |
| 12 | -3.955 | 0.251 | 1.5142 / 56.26 | 11 in the patent, element 6, asphere |
| 13 | 2.639 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.17 | 13 in the patent |
| 15 | infinity | 0.261 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.91434 | -3.6392E-02 | 1.7992E-02 | -1.3909E-01 | 2.9768E-01 | -3.4975E-01 | 1.7681E-01 | -3.1063E-02 |
| 3 | -126.63 | 1.3139E-01 | -2.2489E-01 | 4.5038E-01 | -1.4285E-01 | -1.9035E-01 | -1.2109E-01 | 1.5165E-01 |
| 4 | 1.3329 | -3.7122E-01 | 5.4642E-01 | -2.9404E-01 | 3.0769E-02 | 4.3892E-02 | -2.2254E-01 | 1.3794E-01 |
| 5 | -2.8599 | -3.181E-01 | 4.4798E-01 | -6.3738E-01 | 1.2449E+00 | -2.3537E+00 | 2.2718E+00 | -8.5571E-01 |
| 6 | 1.8274 | -1.3814E-01 | -8.5413E-02 | 8.7772E-02 | -6.473E-01 | 1.6254E+00 | -1.3157E+00 | 2.477E-01 |
| 7 | -170.21 | 2.0886E-01 | -1.2849E+00 | 2.2233E+00 | -2.7513E+00 | 2.4406E+00 | -1.0018E+00 | 4.1149E-02 |
| 8 | 5.5269 | -4.1809E-01 | 5.6196E-01 | -8.4131E-01 | 6.2301E-01 | -1.2884E+00 | 2.21E+00 | -1.1506E+00 |
| 9 | -252540 | 5.9102E-01 | -1.3165E+00 | 5.7395E-01 | 9.4824E-02 | 4.3569E-01 | -3.32E-01 | -6.645E-03 |
| 10 | -2322.8 | 7.9734E-01 | -1.449E+00 | 2.2451E-02 | 1.5405E+00 | -9.1333E-01 | 6.2504E-02 | 6.5834E-04 |
| 11 | 2.1102 | -6.2538E-02 | 3.2147E-01 | -5.163E-01 | 3.4597E-01 | -1.1094E-01 | 3.7168E-04 | 8.397E-04 |
| 12 | -0.73607 | -4.073E-01 | 6.6957E-02 | 3.8912E-03 | 5.4575E-03 | 9.7609E-03 | 1.2532E-03 | -7.1057E-03 |
| 13 | 0.035932 | -3.8395E-01 | 1.725E-01 | -6.0988E-02 | 2.4045E-02 | -8.5281E-03 | 1.7397E-03 | -1.4354E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.057 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.18 deg | 3.22 | mm | 0.0644 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.1383): the printed height may be that of the image sensor,
  or a rounded field angle.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
- Index: the patent says that the index is at the d line, but 3 of the 4 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.5187 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
