# Wide-angle lens, 7 elements, 6.61 mm, f/1.87

- lens: US9606338B2/example-5
- source: US9606338B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.61
- f_number: 1.87
- half_field_deg: 45.03
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
7 elements and 7 aspheric surfaces. The focal length is 6.61 mm at f/1.87, with a half field of
45.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.0029 | 0.5 | 1.820798 / 42.71 | element 1, asphere |
| 2 | 7.5512 | 3 | air | asphere |
| 3 | 18.6306 | 2.25 | 1.999 / 20.48 | element 2, asphere |
| 4 | 78.2416 | 18.42 | air | asphere |
| 5 | infinity | 1.1 | air | stop |
| 6 | 9.5476 | 3.4 | 1.743198 / 49.29 | element 3, asphere |
| 7 | 756.6887 | 0.1 | air | asphere |
| 8 | 12.4744 | 2.41 | 1.592824 / 68.63 | element 4 |
| 9 | -41.2318 | 0.5 | 1.72825 / 28.46 | element 5 |
| 10 | 6.8968 | 1.4 | air |  |
| 11 | -1508.5284 | 1.75 | 1.496999 / 81.54 | element 6 |
| 12 | -15.4255 | 6.46 | air |  |
| 13 | 34.4464 | 2.6 | 1.568672 / 58.5 | element 7, asphere |
| 14 | -24.6969 | 5.71 | air |  |
| 15 | infinity | 1.17 | 1.516798 / 64.2 |  |
| 16 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.941182 | 1.534431E-03 | -6.944363E-04 | 3.856557E-04 | -1.342201E-04 | 2.49159E-05 | -3.490273E-06 | 7.450241E-07 |
| 2 | -0.7418646 | 1.433442E-03 | -6.979328E-04 | 6.817889E-06 | 2.841986E-04 | -2.06185E-04 | 7.045611E-05 | -1.275394E-05 |
| 3 | -0.0065387 | -2.941207E-04 | -7.878646E-05 | 3.5503E-06 | 1.26213E-06 | 1.266135E-07 | 7.034492E-09 | -1.0309E-10 |
| 4 | 0.936452 | -2.331962E-04 | -8.041827E-05 | 8.399387E-07 | 8.271081E-07 | 7.523126E-08 | 2.794631E-09 | -2.230561E-10 |
| 6 | 0.202287 | -6.129879E-04 | 1.241627E-03 | -1.513778E-03 | 9.29755E-04 | -2.559823E-04 | -1.526669E-05 | 2.727538E-05 |
| 7 | -0.5809851 | -5.760822E-04 | 1.049838E-03 | -7.88689E-04 | 3.414597E-04 | -2.848604E-05 | -3.654138E-05 | 1.379835E-05 |
| 13 | -0.2393791 | -3.442511E-05 | -1.053326E-04 | -5.058737E-05 | 7.024479E-05 | -3.135865E-05 | 6.692929E-06 | -8.448509E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.185946E-07 | 6.538783E-09 | -5.286902E-10 | 1.629015E-10 | 5.499059E-12 | -4.548063E-12 | 3.403725E-13 |
| 2 | 1.045221E-06 | -4.535831E-08 | 3.22682E-08 | -8.579679E-09 | 3.813155E-10 | 5.598549E-11 | 1.663888E-11 |
| 3 | -9.183985E-11 | -1.648948E-11 | -2.252553E-12 | -2.810232E-13 | -3.44879E-14 | -4.040643E-15 | -4.693225E-16 |
| 4 | -6.334422E-11 | -9.809415E-12 | -1.345916E-12 | -1.921741E-13 | -2.822358E-14 | -4.106888E-15 | -5.347499E-16 |
| 6 | -4.451471E-06 | -6.79079E-07 | 1.949304E-07 | 2.205997E-08 | -6.760158E-09 | -7.614439E-10 | 2.095374E-10 |
| 7 | -4.393941E-07 | -7.150542E-07 | 1.512417E-07 | -1.751557E-09 | -5.085664E-09 | 1.328162E-09 | -1.578782E-10 |
| 13 | 1.15827E-07 | -1.31575E-08 | -3.25535E-09 | 1.850601E-09 | -3.321835E-10 | 3.374295E-12 | 6.63889E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -2.720442E-14 | 6.994286E-15 | -7.068432E-16 | 2.277958E-17 |
| 2 | -5.405804E-12 | 3.989246E-13 | 2.324549E-15 | -8.872454E-16 |
| 3 | -3.801573E-17 | 8.841662E-19 | 1.619187E-18 | 5.983787E-19 |
| 4 | -5.301189E-17 | -7.700044E-19 | 1.429198E-18 | 5.654279E-19 |
| 6 | 2.583971E-11 | -9.982452E-12 | 9.47275E-13 | -3.057244E-14 |
| 7 | 1.091443E-11 | -2.54621E-12 | 4.989159E-13 | -3.049888E-14 |
| 13 | -4.043702E-13 | -1.018862E-13 | 1.411461E-14 | -4.908392E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.61 | mm | 0.0264 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
