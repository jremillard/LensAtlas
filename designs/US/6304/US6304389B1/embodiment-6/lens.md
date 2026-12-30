# Zoom lens for a small sensor, 9 elements, 1 to 2.83737 mm, f/2.07 to 3.32

- lens: US6304389B1/embodiment-6
- source: US6304389B1
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.83737
- f_number: 2.07 to 3.32
- half_field_deg: 31.12 to 10.995
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a small image sensor, printed for a shortest focal length of 1. The front
group is negative. 9 elements, 1 aspheric surface, and a glass plate in front of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.07 | 31.12 | 2.64248 | 0.31278 | 0.306 |
| 2 | 1.45631 | 2.38 | 21.485 | 1.54004 | 0.89799 | 0.306 |
| 3 | 2.83737 | 3.32 | 10.995 | 0.36408 | 2.6692 | 0.306 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3344 | 0.1578 | 1.80400 / 46.58 | element 1 |
| 2 | 1.199 | 0.3398 | air |  |
| 3 | -3.8574 | 0.1335 | 1.67790 / 55.34 | element 2 |
| 4 | 2.5779 | 0.085 | air |  |
| 5 | 2.1254 | 0.3155 | 1.84666 / 23.78 | element 3 |
| 6 | 11.1743 | d6 | air |  |
| 7 | infinity | 0.1214 | air | stop |
| 8 | 3.1547 | 0.3155 | 1.80400 / 46.58 | element 4 |
| 9 | -6.3777 | 0.0243 | air |  |
| 10 | 1.7098 | 0.4794 | 1.63930 / 44.89 | element 5 |
| 11 | -2.065 | 0.8495 | 1.78470 / 26.30 | element 6 |
| 12 | 1.1352 | 0.1153 | air |  |
| 13 | 3.6297 | 0.2366 | 1.48749 / 70.24 | element 7 |
| 14 | -111.3138 | 0.4794 | air |  |
| 15 | 2.4154 | 0.2609 | 1.80400 / 46.58 | element 8 |
| 16 | 20.2529 | d16 | air |  |
| 17 | 14.4541 | 0.3034 | 1.60602 / 57.44 | element 9 |
| 18 | -4.2949 | 0.1214 | air | asphere |
| 19 | infinity | 0.4053 | 1.51680 / 64.20 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 2.01885E-01 | -5.75443E-01 | 1.44367E+00 | -1.43251E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 1.45631 | mm | 0.0058 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 2.83737 | mm | 0.0113 | printed | Table 6 in text.md |
| bf_1 | back focal distance | position 1 | 0.306 | mm | 0.02 | printed | Table 6 in text.md |
| bf_2 | back focal distance | position 2 | 0.306 | mm | 0.02 | printed | Table 6 in text.md |
| bf_3 | back focal distance | position 3 | 0.306 | mm | 0.02 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- The patent prints K = 1 for a sphere. That is K = 0 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
