# Camera lens, 8 elements, 19.155 mm, f/2.06

- lens: US8964312B2/example-8
- source: US8964312B2
- example: Example 8, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.155
- f_number: 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 19.155 mm at f/2.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -143.4302 | 1.2 | 1.517417 / 52.43 | element 1 |
| 2 | 11.6703 | 5.5 | air |  |
| 3 | 20.6147 | 2.7 | 1.834 / 37.16 | element 2 |
| 4 | 2742.1811 | 3.38 | air |  |
| 5 | infinity | 3.6 | air | stop |
| 6 | 41.5164 | 0.86 | 1.647689 / 33.79 | element 3 |
| 7 | 9.0026 | 5.5 | 1.804 / 46.57 | element 4 |
| 8 | -42.0839 | 0.59 | air |  |
| 9 | 29.8087 | 2.4 | 1.80348 / 40.45 | element 5, asphere |
| 10 | -141.6629 | 0.4 | air | asphere |
| 11 | infinity | 0.8 | 1.92286 / 18.9 | element 6 |
| 12 | 16.545 | 3.38 | air |  |
| 13 | -7.2645 | 1.9 | 1.80348 / 40.45 | element 7, asphere |
| 14 | -12 | 0.2 | air | asphere |
| 15 | 49.742 | 6.5 | 1.882997 / 40.76 | element 8 |
| 16 | -30.3632 | 6 | air |  |
| 17 | infinity | 2.7 | 1.51633 / 64.14 |  |
| 18 | infinity | 3.439707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | 3.76267672 | -5.70636004E-05 | 6.31322991E-05 | -4.99384464E-05 | 4.53276044E-06 | 7.0270993E-07 | 2.16335454E-07 | -1.01973299E-07 |
| 10 | -1154.48297732 | 5.16014392E-04 | -2.5737928E-04 | 9.63037754E-06 | 1.36365163E-05 | -1.35152204E-06 | -8.36407696E-08 | -2.80335662E-08 |
| 13 | -11.0 | 1.44374813E-03 | -4.70276848E-03 | 1.26192021E-03 | -8.95877705E-05 | -3.58500972E-06 | -8.79993883E-07 | 3.16112436E-07 |
| 14 | -10.31945544 | 3.39093757E-04 | -6.13227765E-04 | 1.76064166E-04 | -6.45501592E-06 | -1.42219886E-06 | 1.90066843E-07 | 3.9161008E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 4.87947458E-09 | 6.28864718E-10 | 9.44440825E-11 | -5.56368924E-12 | -6.36575533E-12 | 7.84831353E-13 | -1.66476918E-14 |
| 10 | 7.15547788E-09 | 2.17661316E-10 | -4.11255102E-11 | -1.44091129E-12 | -3.93136758E-12 | 4.93771098E-13 | 1.50458813E-16 |
| 13 | -1.53761147E-08 | -7.72752505E-10 | 1.05279542E-11 | 0 | 0 | 0 | 0 |
| 14 | -2.02381642E-08 | 2.65132961E-09 | -1.12120754E-10 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.155 | mm | 0.0766 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful:** on the axis the lens is sharp, but the light spot grows to 0.06 mm at a field of 15
  degrees and 0.19 mm at 20 degrees. In the other examples of the patent the space behind surface 12
  is printed about 0.8 mm too small (focal length 1 percent off, and sharp on the axis only with the
  larger space), so the tables of this patent have faults. No repair is certain for this example.
- K is the printed KA minus 1, because the formula of the patent has 1 - KA C²h².
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
