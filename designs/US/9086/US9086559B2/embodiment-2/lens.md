# Miniature camera lens, 5 elements, 2.63 mm, f/2.3

- lens: US9086559B2/embodiment-2
- source: US9086559B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.63
- f_number: 2.3
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, optical imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.63 mm at f/2.3, with a half field of 43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.562 | 0.358 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.008 | 0.031 | air | asphere |
| 3 | infinity | 0.347 | air | stop |
| 4 | -14.616 | 0.25 | 1.607 / 26.6 | element 2, asphere |
| 5 | -7.01 | 0.1 | air | asphere |
| 6 | -1.768 | 0.51 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.317 | 0.1 | air | asphere |
| 8 | -1.253 | 0.384 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.012 | 0.03 | air | asphere |
| 10 | 1.341 | 0.449 | 1.64 / 23.3 | element 5, asphere |
| 11 | 0.735 | 0.55 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.524 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.69181 | -1.6747E-02 | 4.804E-04 | -2.7117E-01 | -1.9596E-01 | 5.1214E-01 | -8.4253E-01 | 0 |
| 2 | -90 | -3.7358E-02 | -5.2123E-01 | 1.4076E+00 | -4.5033E+00 | 6.649E+00 | -3.7835E+00 | 0 |
| 4 | 1 | -3.7256E-01 | 3.2932E-01 | -3.4324E+00 | 9.4175E+00 | -1.4236E+01 | 7.866E+00 | 0 |
| 5 | 1 | -2.3815E-01 | 3.3496E-01 | -1.0956E+00 | 1.4565E+00 | -1.3777E+00 | 5.3086E-01 | 0 |
| 6 | -9.0851 | -1.2601E-01 | 1.9287E-01 | 6.0238E-02 | -4.1473E-01 | 2.7612E-01 | -6.4012E-02 | 0 |
| 7 | -2.3512 | -4.993E-01 | 9.8813E-01 | -1.0621E+00 | 4.9817E-01 | -9.3101E-03 | 0 | 0 |
| 8 | -1 | -3.6016E-01 | 1.2122E+00 | -1.7756E+00 | 1.4612E+00 | -7.5702E-01 | 2.973E-01 | -1.0205E-01 |
| 9 | -6.0064 | -3.7137E-01 | 6.6716E-01 | -7.7579E-01 | 6.0104E-01 | -2.6965E-01 | 5.8896E-02 | -4.474E-03 |
| 10 | -2.9262 | -2.5487E-01 | 7.0389E-02 | -1.0571E-02 | 3.3418E-03 | -7.0191E-04 | 1.2247E-04 | -2.5039E-05 |
| 11 | -3.6894 | -1.3648E-01 | 4.5132E-02 | -1.0792E-02 | 1.2169E-03 | -8.9984E-07 | -1.4829E-05 | 1.7214E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.63 | mm | 0.0105 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.91 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.78 | mm | 0.0542 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.06 | mm | 0.0405 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.58 | mm | 0.0286 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
