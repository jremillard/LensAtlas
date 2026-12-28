# Wide-angle lens, 6 elements, 3.215 mm, f/2.05

- lens: US11402610B2/embodiment-2
- source: US11402610B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.215
- f_number: 2.05
- half_field_deg: 45.34
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.215 mm at f/2.05, with a half field of
45.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop in the patent, stop |
| 2 | 5.184 | 0.277 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 8.99 | 0.029 | air | 2 in the patent, asphere |
| 4 | 2.168 | 0.548 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -9.405 | 0.15 | air | 4 in the patent, asphere |
| 6 | -29.473 | 0.212 | 1.6447 / 22.48 | 5 in the patent, element 3, asphere |
| 7 | 4.831 | 0.308 | air | 6 in the patent, asphere |
| 8 | -3.207 | 0.382 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.933 | 0.111 | air | 8 in the patent, asphere |
| 10 | -0.812 | 0.3 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.162 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.042 | 0.886 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.065 | 1.058 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 10.051 | -1.5972E-01 | -1.3718E-01 | 6.3931E-02 | 6.8212E-01 | -1.6168E+00 | 1.0426E+00 | 5.2953E-02 |
| 3 | -145.11 | -3.076E-01 | 2.2425E-01 | -2.089E-01 | 9.3338E-03 | 6.2184E-01 | -1.1835E+00 | 7.3616E-01 |
| 4 | -8.5361 | 1.5168E-04 | 1.4822E-01 | -9.4705E-02 | -8.3776E-02 | 2.2907E-02 | 7.5147E-02 | -4.19E-03 |
| 5 | -113.21 | -4.4197E-03 | -9.388E-02 | -1.8847E-01 | 1.8515E-01 | 1.0602E-02 | 3.1729E-03 | 3.3868E-02 |
| 6 | 120.81 | -1.4155E-01 | -1.4761E-01 | -8.0605E-02 | 2.241E-01 | 2.0057E-01 | -3.4321E-02 | -1.2445E-01 |
| 7 | 3.8386 | -5.1647E-02 | -7.1579E-02 | 2.2839E-02 | 8.1783E-02 | 1.7734E-02 | -4.5474E-02 | 2.2403E-02 |
| 8 | -4.2458 | -1.1244E-01 | 3.7265E-02 | 1.0008E-02 | -4.8236E-02 | -2.7535E-02 | 7.9014E-02 | 3.1803E-03 |
| 9 | 1.5091 | -1.0871E-01 | 5.7492E-02 | 2.5799E-02 | 9.5214E-03 | 1.2762E-02 | 5.973E-03 | -2.2955E-03 |
| 10 | -6.1282 | -4.8886E-03 | 2.9454E-03 | 1.0237E-02 | -1.5134E-03 | -5.7432E-03 | -2.1074E-03 | 1.2844E-03 |
| 11 | -3.5928 | 4.7366E-02 | -1.5862E-02 | -1.7491E-03 | 2.5589E-04 | 2.1234E-04 | 7.3711E-05 | -1.0458E-05 |
| 12 | -7.0278 | -7.1923E-02 | 1.1043E-02 | 1.184E-04 | -4.4691E-05 | -5.8398E-06 | -2.0749E-06 | 3.344E-07 |
| 13 | -4.3445 | -3.8573E-02 | 6.9696E-03 | -9.3511E-04 | 5.4698E-05 | -4.9822E-07 | -1.0144E-07 | 4.7025E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.215 | mm | 0.0129 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.34 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
