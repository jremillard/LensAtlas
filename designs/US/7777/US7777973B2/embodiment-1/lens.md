# Miniature camera lens, 4 elements, 4.8 mm, f/2.85

- lens: US7777973B2/embodiment-1
- source: US7777973B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 2.85
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging
optical system". It has 4 elements and 6 aspheric surfaces. The focal length is 4.8 mm at f/2.85,
with a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.15644 | 0.963121 | 1.53 / 55.6 | element 1, asphere |
| 3 | -3.86786 | 0.1 | air | asphere |
| 4 | -23.86737 | 0.341086 | 1.755 / 27.38 | element 2 |
| 5 | 4.27838 | 0.676298 | air |  |
| 6 | -1.58816 | 0.410158 | 1.6127 / 27.3 | element 3, asphere |
| 7 | -2.35679 | 0.524788 | air | asphere |
| 8 | 1.8588 | 1.294468 | 1.53 / 55.6 | element 4, asphere |
| 9 | 2.04959 | 0.458366 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.781682 | air |  |
| 12 | infinity | 0.020678 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.062193 | -1.62552E-02 | -5.52733E-03 | -2.518E-02 | 2.76464E-02 | -2.36928E-02 |
| 3 | 0 | -1.83882E-02 | -7.54492E-03 | -2.64668E-02 | 1.10351E-02 | -5.51816E-03 |
| 6 | -0.468375 | -6.25088E-02 | -8.6066E-02 | 1.84654E-01 | -1.47045E-01 | 5.29697E-02 |
| 7 | 0.68031 | -1.46192E-01 | 9.62949E-02 | -3.06657E-02 | 1.8047E-02 | -1.87781E-03 |
| 8 | -6.312525 | -6.51373E-02 | 2.011113E-02 | -2.76819E-03 | 7.665E-06 | 2.11259E-05 |
| 9 | -3.741125 | -3.97781E-02 | 6.18371E-03 | -4.97931E-04 | -1.36965E-05 | 2.02135E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
