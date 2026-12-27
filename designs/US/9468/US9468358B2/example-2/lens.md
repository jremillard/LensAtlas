# Wide-angle lens, 3 elements, 1.008 mm, f/4

- lens: US9468358B2/example-2
- source: US9468358B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.008
- f_number: 4
- half_field_deg: 54.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for an endoscope and
endoscope". It has 3 elements and 4 aspheric surfaces. The focal length is 1.008 mm at f/4, with a
half field of 54.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5547 | 1.58913 / 61.15 | element 1 |
| 2 | 0.4409 | 0.3126 | air | asphere |
| 3 | infinity | 0.0485 | air | stop |
| 4 | 3.3689 | 0.7749 | 1.53389 / 55.96 | element 2, asphere |
| 5 | -0.6274 | 0.1386 | air | asphere |
| 6 | 2.9091 | 0.6933 | 1.53389 / 55.96 | element 3, asphere |
| 7 | infinity | 0.9306 | air |  |
| 8 | infinity | 0.9707 | 1.51633 / 64.14 |  |
| 9 | infinity | -0.055542 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.4736116E-07 | -2.0015989E-01 | 6.132284E-03 | 4.4300431E+00 | 5.3752526E+00 | -9.4564983E+01 | 6.9699227E+02 |
| 4 | 0 | 1.6739695E-02 | -4.9510502E-01 | -1.2203066E+00 | -4.5344621E-01 | 7.1630144E+01 | -9.6440651E+02 | 5.9748108E+03 |
| 5 | -0.68446242 | 4.8337894E-02 | -1.9834323E-01 | -1.2281908E+01 | 1.1820471E+02 | -4.9714469E+02 | 8.4096045E+02 | 9.2683343E+01 |
| 6 | 5.6843897 | 7.0843911E-02 | -8.8950319E-01 | 6.1854369E-01 | 1.1837837E+01 | -3.4603406E+01 | -1.2519098E+02 | 7.8356767E+02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -4.550035E+03 | 2.0997826E+04 | -6.8198382E+04 | 1.5258039E+05 | -2.2396164E+05 | 1.9439236E+05 | -7.5825435E+04 |
| 4 | 8.3511531E+03 | -4.1981326E+05 | 3.1084019E+06 | -1.0894258E+07 | 1.6103948E+07 | 4.3145419E+06 | -2.8525473E+07 |
| 5 | -1.2880381E+03 | 2.9136764E+03 | -2.6156159E+04 | 7.7409092E+04 | -7.9652553E+04 | 7.3397614E+03 | 2.2463974E+04 |
| 6 | -1.1247861E+03 | -5.9525565E+02 | 2.0894369E+03 | 1.6057878E+03 | -6.7236365E+03 | 5.6882669E+03 | -1.5731282E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.008 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.748 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.515 | mm | 0.00606 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.96721). The patent means something else, or the number was misread.
