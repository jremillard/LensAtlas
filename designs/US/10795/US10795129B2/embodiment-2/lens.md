# Miniature camera lens, 6 elements, 3.521 mm, f/2

- lens: US10795129B2/embodiment-2
- source: US10795129B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.521
- f_number: 2
- half_field_deg: 44.925
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.521 mm at f/2, with a half field of
44.925 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.105 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.925 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.551 | 0.235 | 1.519 / 21.44 | element 1, asphere |
| 2 | 2.984 | 0.052 | air | asphere |
| 3 | 3.042 | 0.644 | 1.6154 / 70.02 | element 2, asphere |
| 4 | 27.631 | 0.061 | air | asphere |
| 5 | 3.539 | 0.228 | 1.6017 / 23.5 | element 3, asphere |
| 6 | 2.371 | 0.181 | air | asphere |
| 7 | 5.747 | 0.535 | 1.5566 / 70.02 | element 4, asphere |
| 8 | -38.53 | 0.496 | air | asphere |
| 9 | -4.075 | 0.451 | 1.7076 / 70.02 | element 5, asphere |
| 10 | -6.313 | 0.082 | air | asphere |
| 11 | 1.629 | 0.967 | 1.7516 / 52.66 | element 6, asphere |
| 12 | 1.356048 | 0.433 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.28605 | -2.4632147E-02 | -1.1915707E-02 | -1.4374934E-02 | 2.6988075E-02 | 6.75673E-04 | -6.328422E-03 | -1.0958115E-02 |
| 2 | 3.9093 | -1.9196667E-02 | -6.3645479E-02 | 4.1712623E-02 | 1.4160237E-02 | -2.5428643E-02 | -3.1392294E-02 | 7.041104E-03 |
| 3 | 6.9681 | 4.390442E-03 | -5.773888E-02 | -4.2766645E-02 | 2.1854501E-02 | -7.697316E-03 | 1.3610121E-02 | -5.881788E-02 |
| 4 | -1410 | -6.4712538E-02 | 2.3930394E-02 | -1.2878832E-01 | 5.9608146E-02 | 9.313784E-03 | -1.3613826E-02 | 2.34132E-04 |
| 5 | -8.6495 | -1.4916592E-01 | 3.0563043E-02 | -2.5929187E-02 | -3.2659753E-02 | 8.3933791E-02 | -3.3523781E-02 | 9.32337E-04 |
| 6 | -10.138 | -1.844865E-02 | 3.6869916E-02 | -1.3444529E-01 | 2.0262925E-01 | -1.2315322E-01 | 3.3482669E-02 | -4.209833E-03 |
| 7 | -37.781 | 5.635777E-03 | -1.454191E-02 | 6.6678353E-02 | -5.599582E-02 | -2.572796E-03 | 2.4918266E-02 | -8.930515E-03 |
| 8 | 775.42 | -1.9088343E-02 | -8.0592539E-02 | 1.2575788E-01 | -9.6742868E-02 | 4.2909787E-02 | -6.455133E-03 | -2.73614E-04 |
| 9 | -82.748 | 1.4436855E-01 | -2.9319159E-01 | 3.9421011E-01 | -4.3870794E-01 | 3.0533291E-01 | -1.1603451E-01 | 1.7831618E-02 |
| 10 | -4.7403 | -9.4051849E-02 | 2.1147385E-01 | -2.6272028E-01 | 1.7431427E-01 | -6.5247621E-02 | 1.27E-02 | -9.78E-04 |
| 11 | -12.019 | -9.4051849E-02 | 3.086487E-02 | -3.192124E-03 | 4.93737E-05 | 4.21E-05 | 1.52E-06 | -9.76E-07 |
| 12 | -6.1022 | -1.3778602E-01 | 1.593342E-02 | -2.680379E-03 | 1.83426E-04 | 2.79E-06 | -6.44E-07 | -3.32E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.521 | mm | 0.0141 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.094051849), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
