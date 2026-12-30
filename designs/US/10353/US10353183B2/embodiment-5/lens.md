# Miniature camera lens, 9 elements, 7.357 mm, f/1.2

- lens: US10353183B2/embodiment-5
- source: US10353183B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.357
- f_number: 1.2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 9 elements and 16 aspheric surfaces. The focal length is 7.357 mm at
f/1.2, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6295 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.9997 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.2454576 | 4.001 | 1.544 / 55.96 | element 1, asphere |
| 2 | 8.694486638 | 18.047 | air | asphere |
| 3 | 19.19098407 | 10 | 1.661 / 20.4 | element 2, asphere |
| 4 | 28.92532783 | 5.536 | air | asphere |
| 5 | infinity | 1.259 | air |  |
| 6 | 16.81939528 | 9.042 | 1.544 / 55.96 | element 3, asphere |
| 7 | -14.89483591 | 0.145 | air | asphere |
| 8 | -12.37939063 | 1.525 | 1.661 / 20.4 | element 4, asphere |
| 9 | 161.6615218 | 0.084 | air | asphere |
| 10 | -163.347088 | 4.447 | 1.544 / 55.96 | element 5, asphere |
| 11 | -10.37943203 | 0.05 | air | asphere |
| 12 | 60.01492715 | 0.364 | 1.544 / 55.96 | element 6, asphere |
| 13 | 170.8702429 | 0.05 | air | asphere |
| 14 | 10.39138989 | 4.211 | 1.544 / 55.96 | element 7, asphere |
| 15 | 8.193541607 | 2.769 | air | asphere |
| 16 | 20.58579661 | 2.174 | 1.585 / 27.86 | element 8, asphere |
| 17 | 45.87539651 | 0.5 | air | asphere |
| 18 | infinity | 0.2 | 1.517 / 64.2 | element 9 |
| 19 | infinity | 5.605 | air |  |
| 20 | infinity | -0.011 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 19.86691 | 3.445215E-06 | -3.817675E-08 | 1.182963E-10 | -9.534673E-14 |
| 2 | -0.5281953 | -6.442926E-05 | -1.511598E-07 | -1.345124E-09 | -2.321608E-12 |
| 3 | -0.9160089 | -7.025456E-06 | 2.888502E-07 | -1.031081E-09 | 1.315692E-11 |
| 4 | 8.59497 | -6.274507E-05 | 8.416746E-07 | -5.715452E-09 | 7.906733E-11 |
| 6 | 0.1117947 | -1.248868E-04 | 3.18383E-07 | 8.261522E-09 | -7.382921E-11 |
| 7 | 0.9005434 | -1.250503E-04 | 1.35387E-06 | -7.315375E-09 | 1.195825E-10 |
| 8 | 0.2180481 | 7.693388E-05 | -1.710585E-06 | 2.08831E-08 | 4.244397E-11 |
| 9 | -50 | -1.926452E-04 | 4.296803E-07 | 5.043954E-09 | 4.216277E-11 |
| 10 | 41.80664 | 8.685984E-05 | -4.524145E-07 | -5.767309E-09 | -5.839831E-12 |
| 11 | -6.845659 | 8.969345E-05 | -8.047216E-07 | -9.242761E-09 | 2.822081E-11 |
| 12 | -41.64509 | -6.872017E-05 | -4.4579E-07 | 5.930461E-09 | -8.580317E-11 |
| 13 | 50 | 7.120534E-06 | 4.765182E-07 | -9.886153E-09 | -5.276553E-11 |
| 14 | -0.0468011 | -6.102086E-05 | -2.292008E-06 | 2.03155E-08 | -2.6275E-10 |
| 15 | -7.826917 | -2.629936E-04 | 8.008647E-08 | -1.691147E-09 | 4.11434E-11 |
| 16 | -27.1594 | -1.246684E-04 | -2.046634E-06 | 1.381005E-08 | 2.459707E-10 |
| 17 | 37.70944 | 2.710741E-04 | 3.638254E-06 | -8.492884E-08 | 9.92061E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.3571 | mm | 0.0294 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number was added in the second check from the text of the patent.
