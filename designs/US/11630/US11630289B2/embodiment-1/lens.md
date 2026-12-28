# Miniature camera lens, 5 elements, 7.5 mm, f/2.92

- lens: US11630289B2/embodiment-1
- source: US11630289B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.92
- half_field_deg: 13.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 7.5 mm at f/2.92, with a half field of 13.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.515 | air |  |
| 2 | 12.73 | 1.232 | 1.545 / 56.1 | element 1, asphere |
| 3 | -8.322 | 2.29 | air | asphere |
| 4 | -46.085 | 0.372 | 1.544 / 56 | element 2, asphere |
| 5 | 1.992 | 5.787 | air | asphere |
| 6 | infinity | -0.394 | air | stop |
| 7 | 3.272 | 2.502 | 1.544 / 56 | element 3, asphere |
| 8 | -4.542 | 0.427 | air | asphere |
| 9 | -4.198 | 0.542 | 1.686 / 18.4 | element 4, asphere |
| 10 | 34.259 | 1.397 | air | asphere |
| 11 | 19.082 | 0.854 | 1.686 / 18.4 | element 5, asphere |
| 12 | -12.033 | 1 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.2047E-03 | -1.9268E-04 | 3.8338E-05 | -2.6068E-06 | -3.2172E-08 | 1.1975E-08 | 0 |
| 3 | 0 | 7.1078E-03 | -8.6847E-04 | 1.6573E-04 | -2.29E-05 | 1.7386E-06 | -5.0355E-08 | 0 |
| 4 | 0 | -7.619E-02 | 4.5462E-02 | -2.1017E-02 | 6.5079E-03 | -1.1826E-03 | 9.4223E-05 | 0 |
| 5 | 0 | -1.1372E-01 | 5.6887E-02 | -2.9369E-02 | 9.7107E-03 | -1.9181E-03 | 1.5461E-04 | 0 |
| 7 | 0 | -4.279E-03 | 1.3359E-03 | -1.3549E-03 | 7.8283E-04 | -2.3273E-04 | 2.8475E-05 | -3.4129E-07 |
| 8 | 0 | 7.0203E-03 | 3.8251E-03 | -6.4021E-03 | 5.2091E-03 | -2.3084E-03 | 5.3734E-04 | -5.106E-05 |
| 9 | 0 | 6.3622E-02 | -3.4629E-02 | 1.4537E-02 | -4.2245E-03 | 7.7101E-04 | -6.4609E-05 | 0 |
| 10 | 0 | 7.0316E-02 | -3.7496E-02 | 1.7154E-02 | -7.885E-03 | 3.1222E-03 | -7.9131E-04 | 8.7752E-05 |
| 11 | 0 | 1.6736E-02 | -1.1716E-02 | 5.8994E-03 | -3.2712E-03 | 1.1961E-03 | -2.6E-04 | 2.3273E-05 |
| 12 | 0 | 7.1574E-03 | -4.9477E-03 | 1.0448E-03 | -2.2425E-04 | -3.402E-06 | 3.2643E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.43 | mm | 0.0754 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.42 | mm | 0.0434 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.88 | mm | 0.087 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
