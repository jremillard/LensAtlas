# Wide-angle camera lens, 10.3 mm, f/4.1

- lens: US9164260B2/example-8
- source: US9164260B2
- example: Example 8, in text.md
- type: camera lens, wide-angle
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10.3 to None
- f_number: 4.1 to None
- half_field_deg: 64.87 to None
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

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d7 | d20 | bf |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 10.3 | 4.1 | 64.87 | 6.16247 | 3.5 | 38.09947 |
| 2 | 389.8539 | not given | not given | not given | 6.4907 | 3.0733 | 38.19794 |
| 3 | 80.8156 | not given | not given | not given | 7.46118 | 1.81167 | 38.48909 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.3283 | 4 | 1.816000 / 46.63 | element 1 |
| 2 | 24.0441 | 6.3 | air |  |
| 3 | 28.432 | 3.5 | 1.729030 / 54.04 | element 2 |
| 4 | 9.8843 | 14.3852 | air | asphere |
| 5 | 203.7704 | 2 | 1.497820 / 82.56 | element 3 |
| 6 | 40 | 0.5 | 1.553890 / 38.09 | element 4 |
| 7 | 53.2395 | d7 | air | asphere |
| 8 | 103.6242 | 9.9182 | 1.717360 / 29.52 | element 5 |
| 9 | -18.7399 | 1.5 | 1.816000 / 46.63 | element 6 |
| 10 | 9.5569 | 10.7268 | 1.620040 / 36.30 | element 7 |
| 11 | -40.5784 | 0.8 | air |  |
| 12 | 219.4076 | 2.5 | 1.516800 / 64.12 | element 8 |
| 13 | -10.3951 | 1 | 1.755000 / 52.29 | element 9 |
| 14 | 304.2368 | 0.1 | air |  |
| 15 | 25.0985 | 4.167 | 1.517420 / 52.32 | element 10 |
| 16 | -15.1651 | 0.5 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 108.6101 | 2.5 | 1.516800 / 64.12 | element 11 |
| 19 | -11.1953 | 0.8 | 1.772500 / 49.61 | element 12 |
| 20 | 150.0647 | d20 | air |  |
| 21 | 368.0403 | 3 | 1.516800 / 64.12 | element 13 |
| 22 | -20.0562 | 0.1 | air |  |
| 23 | -86.4414 | 1 | 1.834810 / 42.72 | element 14 |
| 24 | 22.2385 | 5.5 | 1.497820 / 82.52 | element 15 |
| 25 | -23.903 | 0.1 | air |  |
| 26 | 86.6834 | 7.5 | 1.497820 / 82.52 | element 16 |
| 27 | -14.7423 | 1 | 1.772500 / 49.61 | element 17 |
| 28 | -38.2138 | bf | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.8192 | -5.8346E-06 | 4.6102E-08 | -9.2175E-11 | -2.3972E-13 | -1.9598E-16 | 1.2623E-19 | -1.6852E-20 | -2.1704E-23 |
| 7 | -13.406 | 2.6331E-05 | -4.6913E-08 | 1.6921E-11 | 5.7964E-13 | 2.7098E-15 | -2.1332E-17 | -1.9412E-20 | 3.2926E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.0412 | printed | table 8 |
| bf_1 | paraxial image distance from the last surface | position 1 | 38.09947 | mm | 0.152 | printed | table 8 |
| bf_2 | paraxial image distance from the last surface | position 2 | 38.19794 | mm | 0.153 | printed | table 8 |
| bf_3 | paraxial image distance from the last surface | position 3 | 38.48909 | mm | 0.154 | printed | table 8 |
| m_2 | magnification | position 2 | -0.025 |  | 0.0001 | printed | table 8 |
| m_3 | magnification | position 3 | -0.1 |  | 0.0004 | printed | table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
