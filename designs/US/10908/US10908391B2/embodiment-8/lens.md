# Infrared lens, 4 elements, 2.44 mm, f/1.12

- lens: US10908391B2/embodiment-8
- source: US10908391B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 2.44
- f_number: 1.12
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.44 mm at f/1.12, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.759 | 0.619 | 1.617 / 23.5 | element 1, asphere |
| 2 | 3.51 | 0.105 | air | asphere |
| 3 | infinity | 0.314 | air | stop |
| 4 | 4.494 | 0.416 | 1.617 / 23.5 | element 2, asphere |
| 5 | 7.046 | 0.29 | air | asphere |
| 6 | -2.227 | 0.535 | 1.617 / 23.5 | element 3, asphere |
| 7 | -1.229 | 0.03 | air | asphere |
| 8 | 1.245 | 0.444 | 1.617 / 23.5 | element 4, asphere |
| 9 | 0.978 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.881 | 2.3348E-01 | -2.448E-01 | 2.038E-01 | -1.1895E-01 | 4.3501E-02 | -1.05E-02 | 0 |
| 2 | -90 | 1.9203E-01 | -4.9061E-01 | 7.5071E-01 | -7.5333E-01 | 3.8843E-01 | -7.9403E-02 | 0 |
| 4 | -4.8823 | -7.181E-02 | -1.4607E-01 | 2.6852E-02 | -6.3763E-02 | 4.7698E-02 | -7.7635E-03 | 0 |
| 5 | -8.1405 | 7.6502E-02 | -3.1576E-01 | 4.2808E-01 | -5.5621E-01 | 3.3548E-01 | -7.3061E-02 | 0 |
| 6 | -0.017544 | 3.2432E-01 | -4.6913E-01 | 2.2019E-01 | 6.4603E-01 | -1.3503E+00 | 9.2906E-01 | -2.1884E-01 |
| 7 | -2.6419 | -5.5264E-02 | -4.2963E-02 | 1.0586E-01 | -3.6683E-02 | -7.458E-02 | 7.1589E-02 | -1.636E-02 |
| 8 | -0.88281 | -3.4017E-01 | 1.8661E-01 | -1.1299E-01 | 6.0287E-02 | -2.411E-02 | 5.8607E-03 | -5.9363E-04 |
| 9 | -1.0665 | -3.8304E-01 | 2.6189E-01 | -1.4928E-01 | 5.8434E-02 | -1.4461E-02 | 1.9232E-03 | -9.6221E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 18.92 | mm | 0.151 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.11 | mm | 0.161 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
