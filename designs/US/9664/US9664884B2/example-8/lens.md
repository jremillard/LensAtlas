# Wide-angle lens, 17 elements, 10 mm, f/1.92

- lens: US9664884B2/example-8
- source: US9664884B2
- example: Example 8, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.92
- half_field_deg: 51.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 17 elements and 6 aspheric surfaces. The focal length is 10 mm at f/1.92,
with a half field of 51.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.115 | 6.39 | 1.491 / 57.56 | element 1, asphere |
| 2 | -289.776 | 2.45 | air | asphere |
| 3 | 87.814 | 5.4 | 1.491 / 57.56 | element 2, asphere |
| 4 | 97.035 | 12.08 | air | asphere |
| 5 | 1139.31 | 2.46 | 1.79952 / 42.22 | element 3 |
| 6 | 26.717 | 20.11 | air |  |
| 7 | -77.907 | 3.59 | 1.58913 / 61.13 | element 4 |
| 8 | 70.317 | 6.99 | air |  |
| 9 | 507.225 | 8.95 | 1.56732 / 42.82 | element 5 |
| 10 | -47.788 | 2.33 | 1.58913 / 61.13 | element 6 |
| 11 | -37035.054 | 14.23 | air |  |
| 12 | 86.907 | 8.16 | 1.804 / 46.58 | element 7 |
| 13 | -104.088 | 19.55 | air |  |
| 14 | 87.37 | 5.09 | 1.8061 / 33.27 | element 8 |
| 15 | 1696.701 | 3.82 | air |  |
| 16 | -65.881 | 1.47 | 1.801 / 34.97 | element 9 |
| 17 | -332.96 | 19.85 | air |  |
| 18 | 47.446 | 5.73 | 1.497 / 81.54 | element 10 |
| 19 | -199.871 | 8.13 | air |  |
| 20 | 56.588 | 1.73 | 1.8061 / 40.93 | element 11, asphere |
| 21 | 24.298 | 1.58 | air | asphere |
| 22 | 34.032 | 10.79 | 1.497 / 81.54 | element 12 |
| 23 | -15.277 | 1.96 | 1.804 / 46.58 | element 13 |
| 24 | -78.838 | 0.98 | air |  |
| 25 | -82.313 | 2.56 | 1.804 / 46.58 | element 14 |
| 26 | 40.945 | 6.28 | 1.497 / 81.54 | element 15 |
| 27 | -44.576 | 0.29 | air |  |
| 28 | 82.655 | 8.76 | 1.497 / 81.54 | element 16 |
| 29 | -34.833 | 0.3 | air |  |
| 30 | 238.184 | 5.89 | 1.57099 / 50.8 | element 17 |
| 31 | -65.101 | 17.3 | air |  |
| 32 | infinity | 24.56 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.007768 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.1386138 | 1.5787236E-17 | 2.1795372E-05 | 4.1616684E-06 | -5.3634947E-07 | 2.7512914E-08 | -7.9154444E-10 | 1.2655301E-11 |
| 2 | 19.105506 | 9.6026427E-18 | 3.7840197E-05 | 4.4618104E-06 | -4.42251E-07 | 8.9136052E-09 | -9.3816195E-11 | 1.5294993E-11 |
| 3 | 2.8679534 | 0 | 2.962582E-05 | 3.7095851E-06 | -3.0302682E-07 | -1.1566986E-08 | 9.9035287E-10 | 1.1285323E-11 |
| 4 | 4.6811732 | 6.9350545E-20 | 2.049843E-05 | 2.0205124E-06 | -1.6694176E-07 | -1.3315496E-08 | 9.6296953E-10 | 2.708941E-11 |
| 20 | 0 | 0 | -3.1279278E-06 | 0 | -6.561363E-09 | 0 | 2.3869561E-10 | 0 |
| 21 | 0 | 0 | -6.9806314E-06 | 0 | -2.8295041E-08 | 0 | 2.1764511E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.9133205E-14 | -4.101065E-15 | 1.0384394E-16 | -1.0082092E-18 | 2.5845927E-22 | 4.073912E-23 | 2.6762094E-25 |
| 2 | -5.7144337E-13 | -6.7935265E-16 | 2.9860567E-16 | -1.6336686E-18 | -8.69621E-20 | 7.8627258E-22 | 1.1757168E-23 |
| 3 | -1.5931024E-12 | 2.9189529E-15 | 1.360666E-15 | -1.2669203E-17 | -5.9062919E-19 | 8.2196738E-21 | 1.0252433E-22 |
| 4 | -2.4270243E-12 | -1.8722421E-14 | 3.0204589E-15 | -4.1536775E-18 | -1.8475269E-18 | 1.039613E-20 | 4.4601992E-22 |
| 20 | -5.3418211E-14 | 0 | -1.2058048E-15 | 0 | -2.6025259E-21 | 0 | 1.3423093E-24 |
| 21 | 4.5304186E-14 | 0 | -1.7218147E-15 | 0 | -3.0972248E-18 | 0 | 9.6371765E-26 |

| surface | A17 | A18 |
|---|---|---|
| 1 | -3.9718364E-27 | 0 |
| 2 | -1.3855471E-25 | 0 |
| 3 | -1.736514E-24 | 0 |
| 4 | -3.3391728E-24 | 0 |
| 20 | 0 | 5.809089E-30 |
| 21 | 0 | -1.5764369E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
