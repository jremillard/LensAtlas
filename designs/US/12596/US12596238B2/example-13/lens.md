# Infrared lens, 14 elements, 3.19 mm, f/1.87

- lens: US12596238B2/example-13
- source: US12596238B2
- example: Example 13, TABLE-US-00037 in text.md
- type: infrared lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 1.87
- half_field_deg: 93.7
- wavelength_um: 1.52958
- reading: program

## Description

An infrared lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device". It has
14 elements and 4 aspheric surfaces. The focal length is 3.19 mm at f/1.87, with a half field of
93.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 1.52958 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 93.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.1601 | 3.6237 | 1.94732 / 6.95 | element 1 |
| 2 | 31.3101 | 9.3877 | air |  |
| 3 | 31.8121 | 11.9137 | 2.27234 / 5.63 | element 2 |
| 4 | 13.0376 | 7.356 | air |  |
| 5 | -3007.5741 | 4.3374 | 1.94732 / 6.95 | element 3, asphere |
| 6 | 16.3596 | 2.8213 | air | asphere |
| 7 | 34.642 | 1.7754 | 1.94732 / 6.95 | element 4 |
| 8 | 20.2174 | 4.5996 | air |  |
| 9 | -12.6405 | 2.3914 | 1.43023 / 22.04 | element 5 |
| 10 | 111.9482 | 7.7694 | 1.86146 / 5.84 | element 6 |
| 11 | -21.2531 | 3.8278 | air |  |
| 12 | 31.7882 | 17.76 | 1.42625 / 24.99 | element 7 |
| 13 | -28.4769 | 9.9287 | air |  |
| 14 | infinity | 1.2028 | air | stop |
| 15 | -11.5002 | 0.8897 | 1.43023 / 22.04 | element 8 |
| 16 | -10.9353 | 0.6096 | air |  |
| 17 | 13.8387 | 4.7663 | 1.42625 / 24.99 | element 9 |
| 18 | -9.7038 | 0.8066 | 1.80944 / 6.9 | element 10 |
| 19 | -481.6093 | 0.2629 | air |  |
| 20 | 52.9812 | 3.1979 | 1.43023 / 22.04 | element 11 |
| 21 | -13.4856 | 0.4395 | air |  |
| 22 | -51.9591 | 0.7148 | 1.78784 / 12.21 | element 12 |
| 23 | 42.8393 | 1.4955 | 1.64722 / 12.33 | element 13 |
| 24 | 143.4306 | 0.3581 | air |  |
| 25 | 23.5249 | 5.1654 | 1.4861 / 19.45 | element 14, asphere |
| 26 | -14.3922 | 1 | air | asphere |
| 27 | infinity | 1 | 1.5005 / 13.45 |  |
| 28 | infinity | 7.8688 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -28755175 | -1.3174583E-19 | 3.0521992E-05 | 7.2636088E-06 | -1.6414799E-07 | -8.9611934E-08 | 2.8927067E-09 | 5.6459406E-10 |
| 6 | 0.0330633 | -3.7546441E-20 | -4.8895745E-05 | 6.2706647E-05 | -9.906418E-08 | -2.0035481E-06 | 9.7755213E-08 | 3.584747E-08 |
| 25 | 1.9707887 | -8.0951286E-20 | -5.9480611E-05 | -2.7709189E-05 | -1.8074862E-05 | 1.4136715E-06 | 2.7679401E-06 | -4.0029155E-08 |
| 26 | -2.1101276 | 0 | -3.5315165E-05 | 6.3787462E-06 | -1.7818839E-05 | 1.0884153E-06 | 1.2682153E-06 | -1.128613E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | -4.794757E-11 | -2.0865694E-12 | 3.2593679E-13 | 5.0546941E-15 | -1.1482059E-15 | -7.6914506E-18 | 2.2030977E-18 |
| 6 | -1.8995008E-09 | -4.0513867E-10 | 1.2411651E-11 | 2.8977143E-12 | 2.5211691E-15 | -1.2590975E-14 | -4.0006426E-16 |
| 25 | -2.2457908E-07 | 5.4403279E-11 | 1.0456962E-08 | 4.4811664E-11 | -2.9276687E-10 | -1.6130323E-12 | 4.8877089E-12 |
| 26 | -3.3722703E-08 | 6.0149791E-09 | -5.1649292E-10 | -1.9159948E-10 | 5.7561342E-11 | 3.6326485E-12 | -1.5333236E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 5 | 6.7595581E-21 | -2.2003089E-21 | -2.6172046E-24 | 8.9943387E-25 |
| 6 | 3.0140742E-17 | 1.7554217E-18 | -3.033596E-20 | -2.413652E-21 |
| 25 | 2.4238208E-14 | -4.4922824E-14 | -1.3883374E-16 | 1.7530244E-16 |
| 26 | -3.7656809E-14 | 1.8515373E-14 | 1.6370608E-16 | -8.7365996E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00037 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.54 | mm | 0.0382 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field,
  wavelength.
- Indices and the printed ν values refer to 1529.58 nm (short-wave infrared); the ν values are not
  d-line Abbe numbers.
