# Zoom lens for a small sensor, 10 elements, 1 to 4.76775 mm, f/1.86 to 4

- lens: US6304389B1/embodiment-1
- source: US6304389B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 4.76775
- f_number: 1.86 to 4
- half_field_deg: 40.39 to 9.075
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a small image sensor, printed for a shortest focal length of 1. The front
group is negative. 10 elements, 2 aspheric surfaces, and a glass plate in front of the sensor.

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

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 1 | 1.86 | 40.39 | 5.60273 | 0.33898 | 0.424 |
| 2 | 2.03388 | 2.45 | 21.305 | 2.21683 | 1.78337 | 0.424 |
| 3 | 4.76775 | 4 | 9.075 | 0.33898 | 5.60273 | 0.424 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4814 | 0.2203 | 1.75500 / 52.32 | element 1, asphere |
| 2 | 1.7086 | 1.0685 | air |  |
| 3 | -5.4095 | 0.1864 | 1.48749 / 70.24 | element 2 |
| 4 | 3.1858 | 0.0254 | air |  |
| 5 | 2.8 | 0.5179 | 1.84666 / 23.78 | element 3 |
| 6 | 6.7296 | d6 | air |  |
| 7 | infinity | 0.1695 | air | stop |
| 8 | 6.3456 | 0.4568 | 1.75500 / 52.32 | element 4 |
| 9 | -5.0365 | 0.1695 | 1.84666 / 23.78 | element 5 |
| 10 | -8.5438 | 0.0254 | air |  |
| 11 | 1.9093 | 0.7975 | 1.56384 / 60.69 | element 6 |
| 12 | -4.4635 | 1.3384 | 1.80100 / 34.96 | element 7 |
| 13 | 1.4288 | 0.256 | air |  |
| 14 | 10.687 | 0.3775 | 1.48749 / 70.24 | element 8 |
| 15 | -5.6077 | 0.0254 | air |  |
| 16 | 2.0229 | 0.4397 | 1.69100 / 54.84 | element 9 |
| 17 | 4.8291 | d17 | air |  |
| 18 | 2.9661 | 0.4008 | 1.66547 / 55.18 | element 10 |
| 19 | 18.395 | 0.1525 | air | asphere |
| 20 | infinity | 0.5661 | 1.51680 / 64.20 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.9835E-03 | -7.2532E-05 | 6.1279E-05 |
| 19 | 0 | 3.2862E-02 | -1.7713E-02 | 6.619E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 2.03388 | mm | 0.0081 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 4.76775 | mm | 0.0191 | printed | Table 1 in text.md |
| bf_1 | back focal distance | position 1 | 0.424 | mm | 0.02 | printed | Table 1 in text.md |
| bf_2 | back focal distance | position 2 | 0.424 | mm | 0.02 | printed | Table 1 in text.md |
| bf_3 | back focal distance | position 3 | 0.424 | mm | 0.02 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- The patent prints K = 1 for a sphere. That is K = 0 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
