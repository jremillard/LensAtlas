# Miniature camera lens, 4 elements, 4.798 mm, f/2.8

- lens: US8842378B2/example-5
- source: US8842378B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.798
- f_number: 2.8
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 4.798 mm at f/2.8, with a half field of 30.9 degrees.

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
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.699 | 0.569 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -5.293 | 0.1 | air | asphere |
| 4 | -3.408 | 0.3089 | 1.585 / 29 | element 2 |
| 5 | 11.287 | 1.1659 | air |  |
| 6 | -1.697 | 0.561 | 1.585 / 29 | element 3, asphere |
| 7 | -1.958 | 0.05 | air | asphere |
| 8 | 1.39 | 0.5596 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 1.173 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 0.9914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.4749279 | 3.47676E-04 | -6.356825E-02 | 1.175342E-01 | -1.011567E-01 | 0 | 0 | 0 |
| 3 | -41.56986 | -2.68402E-02 | -3.75827E-02 | 8.23775E-02 | -8.343967E-02 | 0 | 0 | 0 |
| 6 | -9.739629 | -1.223769E-01 | 2.995828E-02 | -5.331111E-02 | -9.433028E-02 | 1.673157E-02 | 6.532112E-02 | -4.486481E-02 |
| 7 | 0.2161561 | 2.297158E-02 | 1.518263E-02 | -2.936526E-02 | 3.163314E-03 | 2.74535E-03 | 2.635187E-04 | -2.468953E-05 |
| 8 | -3.207069 | -1.521974E-01 | 4.057291E-02 | -4.701675E-05 | -1.260621E-03 | -3.69241E-05 | 3.763761E-05 | -1.774216E-06 |
| 9 | -2.976996 | -1.374443E-01 | 3.695446E-02 | -3.644394E-03 | -3.609778E-04 | 6.57866E-05 | 5.91832E-06 | -1.434863E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.798 | mm | 0.0192 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
