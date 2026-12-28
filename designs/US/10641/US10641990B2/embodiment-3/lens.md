# Miniature camera lens, 6 elements, 3.8 mm, f/2.1

- lens: US10641990B2/embodiment-3
- source: US10641990B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.1
- half_field_deg: 38.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.8 mm at f/2.1, with a half field of 38.24
degrees.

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
- Half field: 38.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.076 | 0.24 | 1.9229 / 20.88 | 1 in the patent, element 1, asphere |
| 3 | 1.468 | 0.05 | air | 2 in the patent, asphere |
| 4 | 1.362 | 0.628 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -16.37 | 0.528 | air | 4 in the patent, asphere |
| 6 | 7.3 | 0.23 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 3.431 | 0.413 | air | 6 in the patent, asphere |
| 8 | -2.561 | 0.433 | 1.882 / 37.22 | 7 in the patent, element 4, asphere |
| 9 | -2.262 | 0.035 | air | 8 in the patent, asphere |
| 10 | 5.278 | 0.535 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.986 | 0.576 | air | 10 in the patent, asphere |
| 12 | -2.347 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 2.704 | 0.229 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -12.606 | 4.8561E-02 | -7.4578E-02 | -5.9584E-02 | 1.0859E-01 | 2.1024E-02 | -1.4848E-01 | 8.3317E-02 |
| 3 | -8.519 | 2.9988E-02 | -2.3127E-02 | -1.2263E-01 | 1.0921E-01 | 1.8635E-02 | -8.3591E-02 | 4.2904E-02 |
| 4 | -7.4073 | 1.1636E-01 | 8.678E-03 | -7.2799E-02 | 5.4825E-02 | 1.4774E-02 | -2.7768E-02 | 6.5654E-03 |
| 5 | 0.54435 | -3.5839E-02 | 1.7088E-02 | 3.651E-02 | -3.3131E-02 | 2.3079E-02 | -2.5569E-02 | 7.2221E-03 |
| 6 | -0.39531 | -2.9309E-01 | 3.3059E-02 | 6.2264E-02 | -8.4747E-02 | 1.8779E-02 | 1.2115E-01 | -9.0285E-02 |
| 7 | -0.014694 | -2.2974E-01 | 7.5662E-02 | -2.995E-02 | 5.5992E-03 | 2.0841E-02 | 4.0367E-03 | -5.7505E-03 |
| 8 | 1.3997 | 9.9728E-02 | -6.8969E-02 | -9.8638E-05 | -5.3256E-03 | -4.6085E-03 | 4.407E-04 | 3.7023E-03 |
| 9 | -7.1934 | -3.7103E-02 | -1.4329E-03 | -3.2376E-03 | -4.5649E-03 | -3.7668E-04 | 9.6364E-04 | 5.2373E-05 |
| 10 | -0.014017 | -4.707E-02 | 1.6723E-02 | -1.9858E-03 | -8.4485E-04 | 5.7078E-05 | 7.3983E-05 | -1.6537E-05 |
| 11 | -0.0028196 | 4.0767E-02 | 2.0016E-04 | 3.1059E-04 | -1.895E-04 | -5.4304E-05 | -3.0491E-06 | 3.5148E-06 |
| 12 | -4.2891 | -4.9676E-02 | 5.8115E-03 | 1.0315E-03 | 6.2839E-05 | -7.1605E-06 | -2.8332E-06 | -1.0874E-07 |
| 13 | -12.167 | -3.3552E-02 | 3.8197E-03 | -7.3783E-05 | -4.0028E-05 | -6.1367E-07 | -7.5962E-08 | 5.9555E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.24 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
