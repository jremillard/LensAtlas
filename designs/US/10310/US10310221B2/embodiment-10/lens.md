# Infrared lens, 4 elements, 2.25 mm, f/2.4

- lens: US10310221B2/embodiment-10
- source: US10310221B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.25
- f_number: 2.4
- half_field_deg: 50.4
- wavelength_um: 0.855
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.25 mm at f/2.4, with a half field of 50.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.855 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.938 | 0.392 | 1.527 / 55.8 | element 1, asphere |
| 2 | 2.721 | 1.624 | air | asphere |
| 3 | infinity | -0.003 | air | stop |
| 4 | 3.391 | 1.225 | 1.505 / 56.5 | element 2, asphere |
| 5 | -2.445 | 0.856 | air | asphere |
| 6 | -10.649 | 0.48 | 1.615 / 23.8 | element 3, asphere |
| 7 | -2.221 | 0.22 | air | asphere |
| 8 | 7.068 | 1.097 | 1.506 / 56.8 | element 4, asphere |
| 9 | 2.264 | 0.515 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 14.719 | 1.7756E-01 | -9.0967E-02 | 3.8695E-02 | -9.8844E-03 | 1.3315E-03 | -8.1206E-05 |
| 2 | 1.6823 | 2.1601E-01 | -6.9488E-03 | -1.1623E-01 | 1.4642E-01 | -6.5573E-02 | 8.49E-03 |
| 4 | -35.472 | 6.0349E-02 | -1.8314E-01 | 1.9438E-01 | -2.7265E-01 | 1.9815E-01 | -1.3931E-01 |
| 5 | 3.2351 | -3.2483E-02 | -2.8406E-02 | 2.2333E-02 | -9.8615E-03 | -5.3919E-03 | 5.7745E-03 |
| 6 | 63.147 | 5.9397E-03 | 4.1196E-02 | -1.5273E-01 | 1.4339E-01 | -8.5927E-02 | 2.2668E-02 |
| 7 | -4.3056 | 8.1578E-02 | -7.3618E-02 | 5.4701E-02 | -5.2575E-02 | 2.4956E-02 | -3.8306E-03 |
| 8 | 4.1214 | 2.6413E-02 | -8.02E-02 | 4.2749E-02 | -1.0387E-02 | 1.2094E-03 | -5.439E-05 |
| 9 | -0.41105 | -5.1606E-02 | -4.1945E-03 | 3.4225E-03 | -7.2463E-04 | 7.3058E-05 | -3.2646E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.25 | mm | 0.009 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.29 | mm | 0.0423 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.12 | mm | 0.057 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
