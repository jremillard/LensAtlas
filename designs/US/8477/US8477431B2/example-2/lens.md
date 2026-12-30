# Miniature camera lens, 6 elements, 3.82 mm, f/2.8

- lens: US8477431B2/example-2
- source: US8477431B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.8
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.82 mm at f/2.8, with a
half field of 36.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 2.018040 | 0.417 | 1.514 / 56.8 | element 1, asphere |
| 3 | -18.011600 | 0.119 | air | asphere |
| 4 | -28.172900 | 0.339 | 1.583 / 30.2 | element 2, asphere |
| 5 | -17.365200 | 0.231 | air | asphere |
| 6 | -3.420100 | 0.306 | 1.634 / 23.8 | element 3, asphere |
| 7 | 8.166700 | 0.15 | air | asphere |
| 8 | 11.917400 | 0.796 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.330000 | 0.18 | air | asphere |
| 10 | -1.628780 | 0.47 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.978890 | 0.391 | air | asphere |
| 12 | -29.496300 | 0.577 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.181560 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.282 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -12.7895 | 1.8079E-01 | -2.45193E-01 | 2.7098E-01 | -3.10815E-01 | 4.72163E-02 | -2.85768E-02 |
| 3 | -1 | -4.1352E-02 | -2.22245E-02 | -1.72E-01 | 2.57721E-01 | -5.62962E-01 | 3.20589E-01 |
| 4 | -19.145 | -5.24012E-02 | -4.00804E-02 | 1.98912E-01 | -1.01823E+00 | 1.41611E+00 | -6.99005E-01 |
| 5 | -1 | -1.25197E-01 | -7.55759E-02 | 1.09887E-01 | -4.66722E-01 | 4.54599E-01 | -1.14125E-01 |
| 6 | -1 | -2.36532E-01 | -1.02026E-01 | 2.60277E-01 | -5.04569E-01 | 3.50965E-01 | 0 |
| 7 | 47.8716 | -1.15265E-01 | -3.04082E-02 | 1.16782E-01 | -7.60588E-02 | 1.28235E-02 | 0 |
| 8 | -9.30822 | -5.06414E-02 | 4.41101E-02 | -2.03744E-01 | 2.87196E-01 | -1.88618E-01 | 4.3497E-02 |
| 9 | 0.479334 | -5.34204E-02 | 1.4091E-02 | -1.78118E-03 | -4.28535E-03 | 0 | 0 |
| 10 | 0.175671 | 5.33576E-02 | 9.18402E-03 | 3.17603E-03 | 3.17178E-03 | 0 | 0 |
| 11 | -3.43112 | -1.10781E-01 | 1.54508E-01 | -1.36553E-01 | 6.92631E-02 | -1.46475E-02 | 7.2796E-04 |
| 12 | -1 | -6.62049E-02 | -2.40437E-02 | 1.09879E-02 | -1.13304E-03 | -1.84267E-04 | 2.71214E-05 |
| 13 | -5.49365 | -6.89844E-02 | 2.29949E-02 | -7.50639E-03 | 1.60015E-03 | -2.06956E-04 | 1.19296E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
