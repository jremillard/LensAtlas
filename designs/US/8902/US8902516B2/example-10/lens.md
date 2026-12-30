# Camera lens, 6 elements, 1.36 mm, f/2.0

- lens: US8902516B2/example-10
- source: US8902516B2
- example: Example 10, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.36
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.36 mm at f/2.0.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table. The text says that the full field of all examples is about 187
  to 213 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.5803 | 1.1 | 1.755 / 52.3 | element 1 |
| 2 | 4.2212 | 2.2938 | air |  |
| 3 | -12.451 | 1.04 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.9709 | 1.13366 | air | asphere |
| 5 | 3.1309 | 2.55984 | 1.614 / 25.5 | element 3, asphere |
| 6 | 11.2086 | 0.36032 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.6118 | 2.65028 | 1.7725 / 49.6 | element 4 |
| 9 | -3.0702 | 0.2 | air |  |
| 10 | -3.7319 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | infinity | 0.15 | air |  |
| 12 | 5.9238 | 2.18027 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.2424 | 0.15 | air | asphere |
| 14 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.1955 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.9948848E-02 | -1.1137545E-03 | -1.3309814E-03 | -3.0038892E-04 | -3.44023E-05 | 2.5420387E-06 | 2.7105504E-06 |
| 4 | -1.0 | 8.178493E-02 | -3.0331822E-02 | 2.2741218E-02 | 9.6428532E-03 | 2.2291919E-04 | -1.2383655E-03 | -7.3389469E-04 |
| 5 | -1.0 | 7.7132831E-04 | 1.987851E-02 | 2.6597867E-03 | 1.9123889E-03 | 5.7289704E-04 | -3.0423713E-04 | -2.5078518E-04 |
| 6 | -1.0 | -7.924534E-04 | 1.9903167E-02 | 6.1410514E-03 | -1.5761885E-02 | 1.5345355E-02 | 1.9908451E-02 | -2.7725467E-03 |
| 12 | -1.0 | 3.0766875E-03 | -8.1211176E-03 | 3.9751876E-04 | 4.9032983E-04 | 1.2104778E-04 | 1.70595E-05 | 9.8949984E-07 |
| 13 | -1.0 | -3.1515149E-03 | 1.5067387E-02 | -1.6268569E-03 | -7.6255645E-04 | 6.9465913E-06 | 8.9932412E-05 | 3.311259E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 9.6119859E-07 | 2.2817587E-07 | 3.2265177E-08 | -4.0826797E-09 | -4.0363851E-09 | -1.5135919E-09 | -3.3362723E-10 |
| 4 | -2.9319958E-04 | -8.3764309E-05 | -1.0485898E-05 | 6.873694E-06 | 6.7251867E-06 | 3.4494035E-06 | 1.1912463E-06 |
| 5 | -3.3824921E-05 | 4.582415E-05 | 2.9933653E-05 | 7.3725445E-06 | -2.2717191E-06 | -3.3959598E-06 | -1.8878295E-06 |
| 6 | -2.0931303E-02 | -1.6938937E-02 | 1.4767616E-02 | -1.6299221E-02 | 8.4765081E-02 | -7.3983858E-02 | -3.4508226E-02 |
| 12 | -3.5960001E-07 | -3.3942046E-07 | -2.2830939E-07 | -1.5848224E-07 | -6.7176761E-08 | -1.4405761E-08 | 5.218187E-09 |
| 13 | 6.2735765E-06 | -1.3294587E-06 | -1.2770921E-06 | -4.2691728E-07 | -9.6230802E-09 | 8.6283748E-08 | 6.558393E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.7843927E-11 | 3.5471944E-11 | 6.9344125E-12 | -1.1680562E-12 |
| 4 | 1.514409E-07 | -1.2696575E-07 | -9.8807547E-08 | 1.3386159E-08 |
| 5 | -4.1076326E-07 | 1.8133649E-07 | 2.2789366E-07 | -4.7895393E-08 |
| 6 | 1.2025566E-01 | -1.1095032E-01 | 4.0600006E-02 | -2.5151177E-03 |
| 12 | 8.3745456E-09 | 3.9281284E-09 | -4.8761656E-10 | -5.8298476E-10 |
| 13 | -2.3092798E-08 | 9.5595448E-09 | -6.0074431E-09 | 8.2532367E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.36 | mm | 0.006 | printed | lens table of Example 10 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.35 | mm | 0.0588 | printed | lens table of Example 10 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.11 | mm | 0.0249 | printed | lens table of Example 10 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.04 | mm | 0.0323 | printed | lens table of Example 10 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.7 | mm | 0.051 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A12 of surface 13 is -1.2770921E-06, the patent text has -1.2770921E-08. The
  sister examples have this power of ten, and the picture away from the axis is sharper with it.
- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
