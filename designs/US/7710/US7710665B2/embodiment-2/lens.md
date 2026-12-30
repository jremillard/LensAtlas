# Miniature camera lens, 5 elements, 5.683 mm, f/2.8

- lens: US7710665B2/embodiment-2
- source: US7710665B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.683
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.683 mm at f/2.8, with a
half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.689 | 0.7 | 1.58 / 60.8 | element 1, asphere |
| 2 | -9.018 | 0.06 | air | asphere |
| 3 | -42.607 | 0.65 | 1.697 / 55.5 | element 2 |
| 4 | -5.138 | 0.35 | 1.62 / 36.3 | element 3 |
| 5 | 3.482 | 1.25 | air |  |
| 6 | -10.116 | 0.75 | 1.53 / 55.8 | element 4, asphere |
| 7 | -1.824 | 0.54 | air | asphere |
| 8 | -5.637 | 0.7 | 1.53 / 55.8 | element 5, asphere |
| 9 | 2.912 | 1 | air | asphere |
| 10 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.62906695 | -1.586546E-03 | -2.1667106E-03 | 2.3593282E-03 | -2.9911897E-03 | 0 | 0 |
| 2 | 7.429369 | 3.509336E-03 | -6.9489026E-03 | 5.2241357E-03 | -3.8865372E-03 | 0 | 0 |
| 6 | -30.906645 | -3.4341795E-03 | -1.8976439E-02 | -1.5164448E-03 | 2.7381624E-03 | -6.3827435E-04 | 0 |
| 7 | -7.6192476 | -7.3365905E-02 | 2.3122915E-02 | -9.7970961E-03 | 1.6668017E-03 | 1.0266339E-04 | 0 |
| 8 | -150.23362 | -7.9259423E-02 | 9.7681842E-03 | 5.4529934E-03 | -1.9969607E-03 | 2.5354538E-04 | -1.1464844E-05 |
| 9 | -6.9782751 | -5.6644332E-02 | 1.4102023E-02 | -2.2223547E-03 | 1.8282794E-04 | -6.8001721E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.683 | mm | 0.0227 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- A14 of surface 8 is printed without a minus sign. All other examples have it negative, and only
  then real rays at the edge of the field meet.
