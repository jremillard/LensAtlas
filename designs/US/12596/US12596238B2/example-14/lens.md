# Infrared lens, 14 elements, 3.33 mm, f/1.87

- lens: US12596238B2/example-14
- source: US12596238B2
- example: Example 14, TABLE-US-00040 in text.md
- type: infrared lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 1.87
- half_field_deg: 89.2
- wavelength_um: 1.52958
- reading: program

## Description

An infrared lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device". It has
14 elements and 4 aspheric surfaces. The focal length is 3.33 mm at f/1.87, with a half field of
89.2 degrees.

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
- Half field: 89.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.5274 | 3.6212 | 1.94732 / 6.95 | element 1 |
| 2 | 31.2893 | 9.3837 | air |  |
| 3 | 29.0108 | 11.9107 | 2.45627 / 3.72 | element 2 |
| 4 | 13.0364 | 7.3557 | air |  |
| 5 | -3190.0339 | 4.3374 | 1.94732 / 6.95 | element 3, asphere |
| 6 | 16.3596 | 2.8213 | air | asphere |
| 7 | 34.6421 | 1.7754 | 1.94732 / 6.95 | element 4 |
| 8 | 20.2173 | 4.5996 | air |  |
| 9 | -12.6405 | 2.3914 | 1.43023 / 22.04 | element 5 |
| 10 | 111.9484 | 7.7694 | 1.86146 / 5.84 | element 6 |
| 11 | -21.2531 | 3.8278 | air |  |
| 12 | 31.7882 | 17.7601 | 1.42625 / 24.99 | element 7 |
| 13 | -28.4769 | 9.9287 | air |  |
| 14 | infinity | 1.2028 | air | stop |
| 15 | -11.5002 | 0.8897 | 1.43023 / 22.04 | element 8 |
| 16 | -10.9353 | 0.6096 | air |  |
| 17 | 13.8387 | 4.7663 | 1.42625 / 24.99 | element 9 |
| 18 | -9.7038 | 0.8063 | 1.80944 / 6.9 | element 10 |
| 19 | -481.5757 | 0.2627 | air |  |
| 20 | 52.9806 | 3.1975 | 1.43023 / 22.04 | element 11 |
| 21 | -13.4856 | 0.4395 | air |  |
| 22 | -51.9592 | 0.7146 | 1.78784 / 12.21 | element 12 |
| 23 | 42.8394 | 1.4951 | 1.64722 / 12.33 | element 13 |
| 24 | 143.4324 | 0.3573 | air |  |
| 25 | 23.5249 | 5.1655 | 1.4861 / 19.45 | element 14, asphere |
| 26 | -14.3922 | 1 | air | asphere |
| 27 | infinity | 1 | 1.5005 / 13.45 |  |
| 28 | infinity | 7.8735 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -28755175 | -5.8554269E-20 | 3.0520879E-05 | 7.2636638E-06 | -1.6412073E-07 | -8.9613245E-08 | 2.8924375E-09 | 5.6460538E-10 |
| 6 | 0.0330634 | 3.7548157E-20 | -4.8854513E-05 | 6.2712275E-05 | -1.0140173E-07 | -2.0037866E-06 | 9.7832447E-08 | 3.5852832E-08 |
| 25 | 1.9707887 | 3.0355591E-20 | -5.9477468E-05 | -2.7707203E-05 | -1.8073505E-05 | 1.4135437E-06 | 2.7676626E-06 | -4.0024615E-08 |
| 26 | -2.1101276 | -7.8383144E-20 | -3.5316489E-05 | 6.3789879E-06 | -1.7819768E-05 | 1.0884821E-06 | 1.2683036E-06 | -1.1287015E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | -4.7946793E-11 | -2.0866212E-12 | 3.2593959E-13 | 5.0548453E-15 | -1.1482316E-15 | -7.6917211E-18 | 2.2031689E-18 |
| 6 | -1.9008654E-09 | -4.0521147E-10 | 1.2424879E-11 | 2.8983218E-12 | 2.4516021E-15 | -1.2593993E-14 | -3.9988762E-16 |
| 25 | -2.2455093E-07 | 5.4395342E-11 | 1.045539E-08 | 4.4804369E-11 | -2.927155E-10 | -1.6127291E-12 | 4.8867287E-12 |
| 26 | -3.3725638E-08 | 6.0155549E-09 | -5.1654686E-10 | -1.9162116E-10 | 5.7568354E-11 | 3.6331227E-12 | -1.5335371E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 5 | 6.7598339E-21 | -2.2003981E-21 | -2.6173272E-24 | 8.9947693E-25 |
| 6 | 3.0148875E-17 | 1.7553037E-18 | -3.0345064E-20 | -2.413826E-21 |
| 25 | 2.4233044E-14 | -4.4912689E-14 | -1.3880068E-16 | 1.752585E-16 |
| 26 | -3.766238E-14 | 1.8518273E-14 | 1.6373315E-16 | -8.7381202E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00040 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.54 | mm | 0.0382 | printed | TABLE-US-00040 or the text next to it |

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
