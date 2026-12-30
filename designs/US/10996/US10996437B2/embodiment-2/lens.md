# Miniature camera lens, 5 elements, 3.45 mm, f/1.8

- lens: US10996437B2/embodiment-2
- source: US10996437B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 1.8
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.45 mm at f/1.8, with a half field
of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2028 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8675 | 0.5705 | 1.546 / 56.11 | element 1, asphere |
| 2 | -21.1821 | 0.0672 | air | asphere |
| 3 | 4.0826 | 0.3 | 1.666 / 20.37 | element 2, asphere |
| 4 | 1.8993 | 0.2951 | air | asphere |
| 5 | 13.5712 | 0.4821 | 1.546 / 56.11 | element 3, asphere |
| 6 | -13.8626 | 0.4112 | air | asphere |
| 7 | -7.538 | 0.7216 | 1.536 / 55.77 | element 4, asphere |
| 8 | -0.8561 | 0.05 | air | asphere |
| 9 | 16.4645 | 0.42 | 1.546 / 56.11 | element 5, asphere |
| 10 | 0.777 | 0.3618 | air | asphere |
| 11 | infinity | 0.2069 | 1.517 / 64.17 |  |
| 12 | infinity | 0.6137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7857 | 5.3157E-03 | 1.7589E-01 | -1.0918E+00 | 3.6075E+00 | -7.7166E+00 | 1.0537E+01 | -8.9026E+00 |
| 2 | -41.968 | -1.1591E-01 | 3.809E-01 | -9.8447E-01 | 1.7237E+00 | -2.2504E+00 | 2.1408E+00 | -1.4774E+00 |
| 3 | 12.9328 | -1.5931E-01 | 5.6466E-01 | -1.3654E+00 | 2.532E+00 | -3.1565E+00 | 1.7008E+00 | 1.1907E+00 |
| 4 | 0.7209 | -8.7975E-02 | 3.8522E-02 | 1.6711E+00 | -1.0628E+01 | 3.6657E+01 | -7.7624E+01 | 1.0037E+02 |
| 5 | 38.3931 | -1.5882E-01 | 5.1367E-01 | -4.2075E+00 | 2.0913E+01 | -6.6023E+01 | 1.3107E+02 | -1.5848E+02 |
| 6 | 85.7812 | -6.9999E-02 | -3.0878E-01 | 1.5612E+00 | -5.6472E+00 | 1.2733E+01 | -1.827E+01 | 1.6198E+01 |
| 7 | 21.8523 | 5.2519E-02 | -2.6802E-01 | 7.6083E-01 | -1.8845E+00 | 2.9213E+00 | -2.7592E+00 | 1.5321E+00 |
| 8 | -4.5473 | -1.0248E-03 | -2.9509E-01 | 6.968E-01 | -9.706E-01 | 8.4768E-01 | -4.4899E-01 | 1.403E-01 |
| 9 | -99 | -2.4997E-01 | 8.1432E-02 | -1.6122E-02 | 3.568E-02 | -2.9789E-02 | 1.1404E-02 | -2.3264E-03 |
| 10 | -5.996 | -1.3585E-01 | 7.2662E-02 | -3.0409E-02 | 9.797E-03 | -2.6292E-03 | 5.5755E-04 | -8.2677E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 4.2376E+00 | -8.6984E-01 |
| 2 | 7.0409E-01 | -1.7765E-01 |
| 3 | -2.2533E+00 | 9.2527E-01 |
| 4 | -7.2696E+01 | 2.2737E+01 |
| 5 | 1.0608E+02 | -2.973E+01 |
| 6 | -8.1141E+00 | 1.7685E+00 |
| 7 | -4.5452E-01 | 5.5331E-02 |
| 8 | -2.3916E-02 | 1.723E-03 |
| 9 | 2.4744E-04 | -1.0842E-05 |
| 10 | 7.3548E-06 | -2.888E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.17 | mm | 0.0254 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.64 | mm | 0.0451 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 12.64 | mm | 0.101 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.74 | mm | 0.0139 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.51 | mm | 0.0121 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
