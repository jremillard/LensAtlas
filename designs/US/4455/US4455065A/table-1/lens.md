# Television camera zoom lens with automatic focusing, f = 12.2 to 215 mm

- lens: US4455065A/table-1
- source: US4455065A
- example: Table 1, FIG. 21
- type: zoom lens
- elements: 27
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.2329 to 215.284
- wavelength_um: 0.5876
- reading: AI

## Description

An 18 times zoom lens by Canon for television cameras. A glass block between the front lenses sends
out an infrared beam and takes it back, so that the camera measures the distance through its own
lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 32.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d17 | d24 | d31 |
|---|---|---|---|---|
| 1 | 12.2329 | 2.0159 | 171.6342 | 1.5 |
| 2 | 45.4191 | 74.4159 | 80.8184 | 19.9158 |
| 3 | 215.2839 | 113.6159 | 1.8083 | 59.729 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.5 | 1.69680 / 55.50 |  |
| 2 | 316.49 | 26.01 | air |  |
| 3 | -336.67 | 5 | 1.64000 / 60.10 |  |
| 4 | 202.96 | 0.21 | air |  |
| 5 | 196.47 | 16.34 | 1.75520 / 27.50 |  |
| 6 | 712.95 | 1.2 | air |  |
| 7 | 683.2 | 15.1 | 1.62041 / 60.30 |  |
| 8 | -320.94 | 0.5 | air |  |
| 9 | infinity | 25 | 1.51633 / 64.10 | glass block for the focusing beams |
| 10 | infinity | 0.5 | air |  |
| 11 | 1183.49 | 4.5 | 1.80518 / 25.40 |  |
| 12 | 152.98 | 20.27 | 1.48749 / 70.10 |  |
| 13 | -436.16 | 0.21 | air |  |
| 14 | 208.11 | 14.9 | 1.48749 / 70.10 |  |
| 15 | -773.58 | 0.21 | air |  |
| 16 | 137.39 | 15.79 | 1.62041 / 60.30 |  |
| 17 | 558.42 | d17 | air |  |
| 18 | 103.21 | 2.4 | 1.77250 / 49.60 |  |
| 19 | 42.49 | 9.88 | air |  |
| 20 | -3061.1 | 2.2 | 1.77250 / 49.60 |  |
| 21 | 87.01 | 12.46 | air |  |
| 22 | -47.16 | 2.2 | 1.77250 / 49.60 |  |
| 23 | 502.93 | 6.29 | 1.92286 / 21.30 |  |
| 24 | -94.96 | d24 | air |  |
| 25 | -778.37 | 8.92 | 1.48749 / 70.10 |  |
| 26 | -74.07 | 0.3 | air |  |
| 27 | 383.44 | 12.44 | 1.64000 / 60.10 |  |
| 28 | -68.98 | 2.4 | 1.80518 / 25.40 |  |
| 29 | -214.43 | 0.3 | air |  |
| 30 | 78.29 | 10.22 | 1.48749 / 70.10 |  |
| 31 | -940 | d31 | air |  |
| 32 | infinity | 5.96 | air | diaphragm |
| 33 | -50.25 | 1.4 | 1.65160 / 58.60 |  |
| 34 | 36.05 | 4.88 | 1.69895 / 30.10 |  |
| 35 | 71.74 | 9.57 | air |  |
| 36 | -43.61 | 1.5 | 1.64000 / 60.10 |  |
| 37 | -3515.26 | 8.73 | 1.68893 / 31.10 |  |
| 38 | -39.93 | 34 | air |  |
| 39 | 147.43 | 12.33 | 1.48749 / 70.10 |  |
| 40 | -41.61 | 2.2 | 1.75520 / 27.50 |  |
| 41 | -55.38 | 0.2 | air |  |
| 42 | 255.65 | 1.9 | 1.75520 / 27.50 |  |
| 43 | 39.47 | 9.78 | 1.51118 / 51.00 |  |
| 44 | -402.28 | 1.1 | air |  |
| 45 | 63.65 | 5.8 | 1.48749 / 70.10 |  |
| 46 | infinity | 8.3 | air |  |
| 47 | infinity | 69.2 | 1.51633 / 64.10 | prism block |
| 48 | infinity | 8.696286 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.2329 | mm | 0.0489 | printed | below the table |
| f_2 | focal length | position 2 | 45.4191 | mm | 0.182 | printed | below the table |
| f_3 | focal length | position 3 | 215.2839 | mm | 0.861 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent marks no stop. Surface 32 is the only plane surface in air and stands where the
  diaphragm of such a lens is, so it is taken as the stop.
- The two beams for measuring the distance use their own tilted lenses (Tables 2 and 3). They are
  not listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
