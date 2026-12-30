# Zoom lens for a video camera, 11 elements, 1 to 9.66 mm, f/1.65 to 3.12

- lens: US6587280B2/example-3
- source: US6587280B2
- example: EXAMPLE 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.66
- f_number: 1.65 to 3.12
- half_field_deg: 28.75 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a video camera with a range of nearly ten to one. 11 elements, 4 aspheric
surfaces. The plate at the end stands for the filters in front of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.75 | 0.13 | 1.24 | 0.53 | 0.81 | 0.34 | 0.6943 |
| 2 | 1.76 | not given | not given | 1.17 | 0.47 | 0.79 | 0.61 | 0.54 | 0.6922 |
| 3 | 9.66 | 3.12 | 3.25 | 2.93 | 0.1 | 0.16 | 0.95 | 0.2 | 0.7392 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.691 | 0.17 | 1.846660 / 23.8 | element 1 |
| 2 | 3.562 | 0.83 | 1.772499 / 49.6 | element 2 |
| 3 | -21.876 | 0.04 | air |  |
| 4 | 3.046 | 0.41 | 1.804000 / 46.6 | element 3 |
| 5 | 5.919 | d5 | air |  |
| 6 | 2.599 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.782 | 0.34 | air |  |
| 8 | -1.158 | 0.12 | 1.882997 / 40.8 | element 5 |
| 9 | 2.45 | 0.02 | air |  |
| 10 | 1.83 | 0.35 | 1.846660 / 23.8 | element 6, asphere |
| 11 | -1.706 | 0.12 | 1.834807 / 42.7 | element 7 |
| 12 | -6.229 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 1.52 | 0.65 | 1.583130 / 59.4 | element 8, asphere |
| 15 | -28.125 | d15 | air | asphere |
| 16 | 1.768 | 0.12 | 1.922860 / 18.9 | element 9 |
| 17 | 1.073 | 0.77 | 1.622977 / 58.2 | element 10 |
| 18 | -2.936 | d18 | air | asphere |
| 19 | -6.186 | 0.12 | 1.882997 / 40.8 | element 11 |
| 20 | 8.143 | 0.18 | air |  |
| 21 | infinity | 0.9 | 1.516330 / 64.2 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -1.18947 | -1.27818E-02 | -1.17842E-01 | 1.01956E+00 | -4.29624E+00 | 6.68912E+00 |
| 14 | -0.499445 | -2.6321E-02 | 2.24463E-02 | -8.13702E-03 | 0 | 0 |
| 15 | -2037.61 | -9.32678E-04 | 3.40787E-02 | -1.94903E-02 | 2.95735E-03 | 0 |
| 18 | -31.3859 | -6.96114E-02 | 2.26976E-01 | -2.41488E-01 | 9.86735E-02 | 4.34007E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.014 | printed | lens table of EXAMPLE 3 in text.md |
| f_2 | focal length | position 2 | 1.76 | mm | 0.0246 | printed | lens table of EXAMPLE 3 in text.md |
| f_3 | focal length | position 3 | 9.66 | mm | 0.1352 | printed | lens table of EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1 at the wide-angle end, with two or three
  decimals. So the calculated focal lengths differ from the printed ones by up to 1.3 percent.
- The patent does not print the distance of the image. The last thickness is calculated: 0.694,
  0.692, 0.739 mm at the 3 positions.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
