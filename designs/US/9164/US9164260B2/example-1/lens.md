# Wide-angle camera lens, 17.11 mm, f/4.08

- lens: US9164260B2/example-1
- source: US9164260B2
- example: Example 1, in text.md
- type: camera lens, wide-angle
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.11
- f_number: 4.08
- half_field_deg: 63.03
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon for a camera with a mirror: the image lies far behind the last lens. Two
aspheric surfaces; one is a thin plastic layer on glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.7193 | 6 | 1.816000 / 46.63 | element 1 |
| 2 | 35.589 | 8 | air |  |
| 3 | 38.4103 | 5 | 1.744429 / 49.52 | element 2 |
| 4 | 16.3041 | 15.2654 | air | asphere |
| 5 | 46.4851 | 4 | 1.497820 / 82.56 | element 3 |
| 6 | 26.2269 | 7.1871 | air |  |
| 7 | 243.1206 | 3.2 | 1.816000 / 46.63 | element 4 |
| 8 | 38 | 0.3 | 1.553890 / 38.09 | element 5 |
| 9 | 47.2922 | 10.2085 | air | asphere |
| 10 | 89.3594 | 5 | 1.620040 / 36.24 | element 6 |
| 11 | -56.6985 | 2 | 1.772500 / 49.61 | element 7 |
| 12 | 20.1399 | 16.2376 | 1.620040 / 36.30 | element 8 |
| 13 | -44.0814 | 0.1 | air |  |
| 14 | 182.3038 | 7.7 | 1.516800 / 64.12 | element 9 |
| 15 | -18.4419 | 1 | 1.755000 / 52.29 | element 10 |
| 16 | 850.8298 | 0.1 | air |  |
| 17 | 31.8462 | 6 | 1.517420 / 52.32 | element 11 |
| 18 | -28.2936 | 1 | air |  |
| 19 | infinity | 1.5 | air | stop |
| 20 | 747.4754 | 5.8 | 1.516800 / 64.12 | element 12 |
| 21 | -16.2847 | 1 | 1.772500 / 49.61 | element 13 |
| 22 | 133.1446 | 4.9671 | air |  |
| 23 | 79.0725 | 5 | 1.516800 / 64.12 | element 14 |
| 24 | -31.8944 | 0.1 | air |  |
| 25 | -375.6194 | 1 | 1.834810 / 42.72 | element 15 |
| 26 | 26.0116 | 7.5 | 1.497820 / 82.52 | element 16 |
| 27 | -36.6478 | 0.1 | air |  |
| 28 | 4349.62 | 9 | 1.497820 / 82.52 | element 17 |
| 29 | -17.5712 | 1 | 1.772500 / 49.61 | element 18 |
| 30 | -54.0317 | 53.0362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.7893 | 0 | 5.355E-07 | 2.0183E-08 | -5.317E-11 | 6.8393E-14 | 0 | -4.7143E-20 | -2.224E-23 | -5.5629E-26 |
| 9 | -14.908 | 8.1216E-06 | 2.8545E-05 | -2.7419E-08 | -1.6686E-11 | 2.7506E-13 | 1.4148E-15 | -9.3816E-18 | 1.6488E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.11 | mm | 0.0684 | printed | table 1 |
| bf | paraxial image distance from the last surface |  | 53.0362 | mm | 0.212 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
