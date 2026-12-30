# Telephoto lens, 3 elements, 4.73 mm, f/4

- lens: US7646553B2/example-3
- source: US7646553B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.73
- f_number: 4
- half_field_deg: 4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Opto, Inc. from the patent "Imaging optical system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.73 mm at f/4, with a half field of 4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.1075 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.925 | 0.863 | 1.6691 / 55.4 | element 1, asphere |
| 2 | 5.863 | 0.215 | air | asphere |
| 3 | infinity | 0.867 | air | stop |
| 4 | -1.757 | 0.902 | 1.5834 / 30.23 | element 2, asphere |
| 5 | -1.99 | 0.24 | air | asphere |
| 6 | 3.093 | 0.758 | 1.51742 / 52.15 | element 3, asphere |
| 7 | 1.856 | 0.75 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.353463 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.59811284 | -6.3877031E-04 | 6.0714497E-03 | -4.3697258E-03 | -1.2439563E-03 |
| 2 | 1.3643114 | -2.410266E-02 | -4.4416453E-03 | 1.6103239E-02 | -3.8091394E-02 |
| 4 | 0.2993511 | 2.0284143E-03 | -1.8728982E-01 | 5.3630465E-02 | -7.0586498E-02 |
| 5 | -0.35779826 | -7.5436027E-03 | -1.3983007E-02 | -5.6716493E-03 | 6.578425E-03 |
| 6 | -2.200152 | -1.4629082E-01 | 3.6773375E-02 | -3.5191642E-03 | 1.0151373E-04 |
| 7 | -6.7404663 | -7.6611749E-02 | 1.3750076E-02 | -1.961736E-03 | 1.0401028E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.73 | mm | 0.0189 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
