# Zoom lens, 9 elements, 4.00 to 11.40 mm, f/2.88 to 5.07

- lens: US9557536B2/table-7
- source: US9557536B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.00 to 11.40
- f_number: 2.88 to 5.07
- half_field_deg: 36.35 to 14.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens and image pickup device". It has 9
elements and 6 aspheric surfaces. The focal length is 4.00 to 11.40 mm at f/2.88 to 5.07, with a
half field of 36.35 to 14.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.00 | 2.88 | 36.35 | 6.922 | 2.448 | 1.460 |
| 2 | 6.66 | 3.87 | 23.85 | 3.575 | 2.674 | 4.581 |
| 3 | 11.40 | 5.07 | 14.15 | 0.250 | 4.378 | 6.202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.91082 / 35.3 | element 1 |
| 2 | 8.527 | 0.696 | air |  |
| 3 | infinity | 5.049 | 2.00069 / 25.5 | element 2 |
| 4 | infinity | 0.445 | air |  |
| 5 | -5.937 | 0.3 | 1.61800 / 63.4 | element 3 |
| 6 | -91.293 | 0.83 | 1.94594 / 18.0 | element 4 |
| 7 | -13.577 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 5.905 | 2.025 | 1.82080 / 42.7 | element 5, asphere |
| 10 | -6.899 | 0.7 | 1.69895 / 30.1 | element 6 |
| 11 | 3.959 | 1.784 | 1.59201 / 67.0 | element 7 |
| 12 | -8.647 | d12 | air | asphere |
| 13 | -21.083 | 0.3 | 1.54470 / 56.2 | element 8, asphere |
| 14 | 5.160 | d14 | air | asphere |
| 15 | 14.548 | 2.3 | 1.54470 / 56.2 | element 9, asphere |
| 16 | -7.938 | 1.608 | air | asphere |
| 17 | infinity | 0.21 | 1.51680 / 64.2 | filter or cover glass |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 0 | -8.2229E-04 | 0 | 1.321E-04 | -6.9276E-05 | 1.6105E-05 | -1.3852E-06 | 0 |
| 12 | 0 | 0 | 1.8236E-03 | 0 | -1.2125E-04 | 4.7657E-05 | -1.2781E-05 | 1.5336E-06 | 0 |
| 13 | 0 | -1.2209E-02 | 5.1245E-02 | -7.7423E-02 | 4.9824E-02 | -1.2798E-02 | 3.2326E-03 | -4.6735E-04 | 2.7327E-05 |
| 14 | 0 | -1.3583E-02 | 5.0722E-02 | -6.9709E-02 | 4.1709E-02 | -9.4091E-03 | 2.0649E-03 | -2.394E-04 | 8.7788E-06 |
| 15 | 0 | 0 | 1.8367E-03 | 0 | 3.5552E-05 | -1.3027E-05 | 1.2547E-06 | -3.6204E-08 | 0 |
| 16 | 0 | 0 | 3.7182E-03 | 0 | 1.4023E-04 | -4.815E-05 | 4.0143E-06 | -1.1101E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.00 | mm | 0.016 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 6.66 | mm | 0.0266 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 11.40 | mm | 0.0456 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The last distance is not printed. It is calculated from the "Lens entire length" 28.017 of the
  text; the rays meet 0.61 to 0.65 behind the last surface at all three positions.
- Letters stand for the spaces d1, d2 and d3 in the lens table; Table 8 has their numbers. The
  program had taken the effective radii behind them.
