# Miniature camera lens, 6 elements, 3.722 mm, f/2

- lens: US10816767B2/embodiment-2
- source: US10816767B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.722
- f_number: 2
- half_field_deg: 43.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.722 mm at f/2, with a half field of
43.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.204 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.875 | 0.313 | 1.4988 / 56.3 | element 1, asphere |
| 2 | 2.171 | 0.226 | air | asphere |
| 3 | 3.76 | 0.342 | 2.0758 / 56.8 | element 2, asphere |
| 4 | 10.04 | 0.323 | air | asphere |
| 5 | 29.954 | 0.252 | 1.6779 / 21 | element 3, asphere |
| 6 | 29.852 | 0.231 | air | asphere |
| 7 | -2.964 | 0.557 | 1.53 / 70.01 | element 4, asphere |
| 8 | -1.477 | 0.041 | air | asphere |
| 9 | -1.541 | 0.264 | 1.614 / 25.6 | element 5, asphere |
| 10 | -5.506 | 0.186 | air | asphere |
| 11 | 1.314 | 0.847 | 1.5287 / 43.47 | element 6, asphere |
| 12 | 1.64749 | 0.707 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.694 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.31153 | -1.951026E-02 | 3.918869E-03 | -1.7117866E-02 | 1.1794248E-02 | -9.394876E-03 | 2.324383E-03 | -2.452063E-03 |
| 2 | 0.64304 | -1.5998501E-02 | -6.55403E-03 | 4.877762E-03 | -8.46228E-04 | -1.1342559E-02 | 7.505319E-03 | -2.810159E-03 |
| 3 | -19.414 | 2.2099818E-02 | -3.6770118E-02 | -2.529522E-03 | 3.8066651E-02 | -6.6982314E-02 | 3.2797902E-02 | -3.232003E-03 |
| 4 | 0.5203 | -4.5301237E-02 | -2.1568442E-02 | -3.5752572E-02 | 5.9713786E-02 | -6.4952585E-02 | 2.7381494E-02 | -2.348103E-03 |
| 5 | 0 | -8.916502E-02 | -4.0800856E-02 | -5.1143338E-02 | -4.304867E-03 | 2.7728764E-02 | 3.485067E-03 | -2.577487E-03 |
| 6 | 0 | -5.0765017E-02 | 4.2238802E-02 | -1.4238344E-01 | 1.515349E-01 | -8.7952363E-02 | 2.1274716E-02 | 5.3318E-05 |
| 7 | 3.5824 | -3.2745237E-02 | 5.0677988E-02 | 6.9982467E-02 | -5.7192893E-02 | -1.2838064E-02 | 2.0737046E-02 | -3.907834E-03 |
| 8 | -0.30907 | 4.86865E-03 | -3.6515157E-02 | 6.3333908E-02 | -3.6444268E-02 | 1.8208947E-02 | -3.028976E-03 | -1.04574E-04 |
| 9 | -9.7482 | 5.047725E-03 | -1.8933703E-01 | 3.6157689E-01 | -4.3074223E-01 | 3.0135757E-01 | -1.1137718E-01 | 1.6593999E-02 |
| 10 | -20.909 | -1.5696086E-01 | 2.4176498E-01 | -2.5728564E-01 | 1.7115481E-01 | -6.3897111E-02 | 1.24E-02 | -9.72E-04 |
| 11 | -8.8263 | -1.5696086E-01 | 2.9212335E-02 | -2.232876E-03 | -2.16427E-04 | 1.02E-05 | 6.91E-06 | -6.36E-07 |
| 12 | -4.6517 | -1.0452469E-01 | 1.671444E-02 | -2.9299E-03 | 3.04936E-04 | -1.72E-05 | 4.62E-07 | -1.17E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.722 | mm | 0.0149 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15696086), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
