# Wide-angle lens, 8 elements, 2.907 mm, f/1.8

- lens: US12800879B2/embodiment-2
- source: US12800879B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.907
- f_number: 1.8
- half_field_deg: 79.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 8
elements and 8 aspheric surfaces. The focal length is 2.907 mm at f/1.8, with a half field of 79.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.692 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.827 | 0.781 | 1.8478 / 40.83 | element 1 |
| 2 | 2.514 | 2.06 | air |  |
| 3 | -5.373 | 1.116 | 1.8514 / 40.07 | element 2, asphere |
| 4 | -4.144 | 0.27 | air | asphere |
| 5 | -10.003 | 0.6 | 1.4959 / 81.65 | element 3, asphere |
| 6 | 9.355 | 0.1 | air | asphere |
| 7 | -28.308 | 1.8 | 2.0007 / 25.44 | element 4 |
| 8 | -10.011 | 0.1 | air |  |
| 9 | 8.207 | 2.193 | 1.4959 / 81.65 | element 5, asphere |
| 10 | -3.488 | 0.1 | air | asphere |
| 11 | 7.002 | 2.55 | 1.497 / 81.59 | element 6 |
| 12 | -3.48 | 0 | air |  |
| 13 | -3.48 | 0.594 | 1.8052 / 25.48 | element 7 |
| 14 | 7.186 | 0.932 | air |  |
| 15 | 14.146 | 1.277 | 1.7738 / 47.17 | element 8, asphere |
| 16 | -8.646 | 0.5 | air | asphere |
| 17 | infinity | 0.5 | 1.5233 / 54.52 |  |
| 18 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.52274 | 1.0247E-02 | 2.7696E-04 | -8.3043E-05 | -1.9425E-06 | 6.5918E-07 | -4.9372E-08 | 1.578E-09 |
| 4 | -9.4799 | 1.3694E-02 | -6.3031E-04 | 4.6388E-04 | -3.2404E-05 | 3.1668E-07 | 8.3961E-08 | -4.6585E-09 |
| 5 | 1.5569 | 8.3616E-03 | -5.6819E-03 | 2.2107E-03 | -4.0934E-04 | 4.3925E-05 | -2.9448E-06 | 8.4213E-08 |
| 6 | -97.036 | -1.8119E-02 | 1.248E-03 | 5.9065E-04 | -2.1333E-04 | 3.2577E-05 | -2.4368E-06 | 7.4744E-08 |
| 9 | 6.1645 | -5.4042E-03 | 5.3088E-04 | -1.6399E-04 | 5.1498E-05 | -9.961E-06 | 9.693E-07 | -3.8653E-08 |
| 10 | -1.0018 | -8.0577E-05 | -1.6366E-04 | 6.8304E-05 | -1.9351E-05 | 3.4987E-06 | -3.3425E-07 | 1.3007E-08 |
| 15 | -6.3743 | 8.098E-04 | 6.9661E-05 | -4.0093E-05 | 8.9532E-06 | -1.034E-06 | 6.2087E-08 | -1.5113E-09 |
| 16 | -54.53 | -8.6147E-03 | 2.2111E-03 | -4.3291E-04 | 5.8623E-05 | -4.9779E-06 | 2.3764E-07 | -4.8267E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.907 | mm | 0.0116 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Image height 3.9686 mm (half of the printed image circle).
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
