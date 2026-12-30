# Miniature camera lens, 5 elements, 0.94 mm, f/1.64

- lens: US11635590B2/example-4
- source: US11635590B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.94
- f_number: 1.64
- half_field_deg: 48.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
including five lenses of −+−+−, −+−++, −+−−+ or −+−−− refractive powers". It has 5 elements and 10
aspheric surfaces. The focal length is 0.94 mm at f/1.64, with a half field of 48.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: 2.1267 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.6617 | 0.3949 | 1.54 / 55.8 | element 1, asphere |
| 2 | 1.7626 | 2.0586 | air | asphere |
| 3 | 1.1371 | 0.7812 | 1.54 / 55.8 | element 2, asphere |
| 4 | -1.0253 | 0.03 | air | asphere |
| 5 | -50 | 0.3 | 1.64 / 23.8 | element 3, asphere |
| 6 | 1.0753 | 0.108 | air | asphere |
| 7 | -50 | 0.5193 | 1.59 / 61.2 | element 4, asphere |
| 8 | -0.8777 | 0.03 | air | asphere |
| 9 | 1.4571 | 0.3 | 1.64 / 23.8 | element 5, asphere |
| 10 | 0.7719 | 0.1795 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.3867 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.5024 | 4.3552E-01 | -5.9043E-01 | 5.9369E-01 | -4.3638E-01 | 2.2569E-01 | -7.8938E-02 | 1.7693E-02 |
| 2 | 0.2382 | 5.0811E-01 | -5.5977E-02 | -2.4948E+00 | 7.9717E+00 | -1.3543E+01 | 1.3937E+01 | -8.634E+00 |
| 3 | 1.3513 | -2.6156E-01 | 9.7733E-01 | -2.2308E+01 | 1.9731E+02 | -1.0351E+03 | 2.8867E+03 | -3.2149E+03 |
| 4 | 0.2088 | 3.2183E-01 | -4.7288E+00 | 5.9231E+01 | -4.7714E+02 | 2.3878E+03 | -7.6124E+03 | 1.5029E+04 |
| 5 | -99 | -8.015E-01 | -2.9694E+00 | 4.9864E+01 | -3.9716E+02 | 1.9231E+03 | -5.8155E+03 | 1.055E+04 |
| 6 | 0.5931 | -6.9443E-01 | -2.8844E+00 | 2.8101E+01 | -1.4177E+02 | 4.07E+02 | -5.5302E+02 | 2.3635E+02 |
| 7 | -99 | 9.6374E-01 | -4.8783E+00 | 1.2703E+01 | 3.1364E+01 | -4.8888E+02 | 2.2223E+03 | -4.9607E+03 |
| 8 | -0.1871 | 1.1652E+00 | -1.4644E+01 | 1.315E+02 | -7.5721E+02 | 2.9557E+03 | -7.7413E+03 | 1.298E+04 |
| 9 | -0.748 | -3.3553E-01 | -1.197E+01 | 7.7612E+01 | -2.9028E+02 | 6.66E+02 | -8.1057E+02 | 8.3503E+01 |
| 10 | -1.0695 | -8.0195E-01 | -3.9238E+00 | 2.7459E+01 | -8.8319E+01 | 1.7578E+02 | -2.247E+02 | 1.7904E+02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.2909E-03 | 1.3045E-04 |
| 2 | 2.9568E+00 | 4.3006E-01 |
| 3 | -1.9958E+03 | 5.3406E+03 |
| 4 | -1.6715E+04 | 7.9858E+03 |
| 5 | -1.0211E+04 | 3.9316E+03 |
| 6 | -1.8939E+02 | 5.0586E+02 |
| 7 | 5.3552E+03 | -2.179E+03 |
| 8 | -1.2509E+04 | 5.2258E+03 |
| 9 | 1.001E+03 | -8.7578E+02 |
| 10 | -8.0797E+01 | 1.5744E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.94 | mm | 0.02 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 1.2 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the stop 2.1267 behind surface 2 and surface 3 at -0.0681 from the stop. The
  space after surface 2 is the sum.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
