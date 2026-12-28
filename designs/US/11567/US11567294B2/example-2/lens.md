# Camera lens, 7 elements, 20 mm, f/1.22

- lens: US11567294B2/example-2
- source: US11567294B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 1.22
- half_field_deg: 20.5
- wavelength_um: 0.75
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 20 mm at f/1.22, with a half field of 20.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.75 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.8688 | 3.0112 | 1.70504 / 53.34 | element 1, asphere |
| 2 | 40.0579 | 0.2809 | air | asphere |
| 3 | 11.9187 | 3.9303 | 1.8583 / 40.15 | element 2 |
| 4 | infinity | 0.8094 | 1.74591 / 25.96 | element 3 |
| 5 | 7.9375 | 2.2566 | air |  |
| 6 | infinity | 0.9467 | air | stop |
| 7 | -279.4345 | 0.7938 | 1.73995 / 26.96 | element 4 |
| 8 | 7.8809 | 3.933 | 1.8234 / 42.16 | element 5 |
| 9 | -70.8083 | 0.2943 | air |  |
| 10 | 32.1787 | 4.1266 | 1.89607 / 34.68 | element 6 |
| 11 | -97.437 | 2.3578 | air |  |
| 12 | -16.6814 | 0.9437 | 1.57718 / 58.85 | element 7, asphere |
| 13 | -437.1354 | 0.8236 | air | asphere |
| 14 | infinity | 4.3554 | 1.48317 / 69.78 |  |
| 15 | infinity | 0.001098 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.32522780671E-20 | 1.97139220549E-04 | -8.14830060485E-05 | -1.78523301755E-06 | 5.00093632932E-06 | -2.01006326179E-07 | -1.6258606186E-07 |
| 2 | 0 | -5.25446879511E-20 | 2.75797057035E-04 | -9.2186367416E-05 | -1.05939544961E-05 | 7.62418351126E-06 | 2.37030061595E-07 | -3.40354434515E-07 |
| 12 | 0 | -2.6366100183E-19 | 7.6906248588E-04 | -7.18299861513E-04 | -3.08191153641E-04 | 1.50573726118E-04 | 4.39228040393E-05 | -1.57941357509E-05 |
| 13 | 0 | 5.47584763622E-19 | 5.58824086012E-04 | -5.82014482848E-04 | -2.29317418771E-04 | 1.13286655116E-04 | 2.89734819894E-05 | -1.25227096387E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 8.0284285907E-09 | 3.21435926726E-09 | -1.25841502631E-10 | -3.95114488881E-11 | 8.5626483817E-13 | 2.84101492191E-13 | -1.79822775488E-15 |
| 2 | -6.32468114389E-10 | 8.78723582983E-09 | -7.33040191726E-11 | -1.31196702413E-10 | 1.26756245226E-12 | 1.05273629881E-12 | -6.59016147259E-15 |
| 12 | -4.28451185219E-06 | 9.71926363898E-07 | 2.71578958427E-07 | -3.62108448017E-08 | -1.04315161236E-08 | 7.94286727242E-10 | 2.15017706391E-10 |
| 13 | -2.07231984985E-06 | 7.8428937508E-07 | 9.25637246389E-08 | -2.93262080469E-08 | -2.55738498084E-09 | 6.47330644407E-10 | 3.94270153628E-11 |

| surface | A17 | A18 | A19 |
|---|---|---|---|
| 1 | -9.32964843676E-16 | 0 | 0 |
| 2 | -3.51745715125E-15 | 0 | 0 |
| 12 | -9.21696448554E-12 | -1.79494919263E-12 | 4.14669863561E-14 |
| 13 | -7.76955539348E-12 | -2.54988418907E-13 | 3.9006917488E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.76 | mm | 0.015 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
