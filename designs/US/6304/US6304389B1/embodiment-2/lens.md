# Zoom lens for a small sensor, 10 elements, 1 to 4.76779 mm, f/1.97 to 4.2

- lens: US6304389B1/embodiment-2
- source: US6304389B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 4.76779
- f_number: 1.97 to 4.2
- half_field_deg: 40.395 to 9.07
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

| position | focal length | F-number | half field (deg) | d6 | d18 | d22 |
|---|---|---|---|---|---|---|
| 1 | 1 | 1.97 | 40.395 | 5.68836 | 0.33898 | 0.424 |
| 2 | 2.0339 | 2.58 | 21.245 | 2.24738 | 1.80687 | 0.424 |
| 3 | 4.76779 | 4.2 | 9.07 | 0.33899 | 5.68835 | 0.424 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.5213 | 0.2203 | 1.75500 / 52.32 | element 1, asphere |
| 2 | 1.693 | 1.0212 | air |  |
| 3 | -5.1258 | 0.1864 | 1.56384 / 60.69 | element 2 |
| 4 | 3.6093 | 0.0254 | air |  |
| 5 | 3.0746 | 0.5285 | 1.84666 / 23.78 | element 3 |
| 6 | 11.3974 | d6 | air |  |
| 7 | infinity | 0.1695 | air | stop |
| 8 | 9.1185 | 0.3782 | 1.75500 / 52.32 | element 4 |
| 9 | -10.4597 | 0.0254 | air |  |
| 10 | 2.7302 | 0.3876 | 1.75700 / 47.82 | element 5 |
| 11 | 5.2755 | 0.0254 | air |  |
| 12 | 2.7963 | 0.5268 | 1.56883 / 56.32 | element 6 |
| 13 | -9.2484 | 1.3584 | 1.84666 / 23.78 | element 7 |
| 14 | 1.5499 | 0.3615 | air |  |
| 15 | -36.649 | 0.338 | 1.51633 / 64.14 | element 8 |
| 16 | -5.4324 | 0.0254 | air |  |
| 17 | 2.497 | 0.4117 | 1.80100 / 34.96 | element 9 |
| 18 | 7.4341 | d18 | air |  |
| 19 | 2.9661 | 0.3999 | 1.66547 / 55.18 | element 10, asphere |
| 20 | 17.6272 | 0.1525 | air |  |
| 21 | infinity | 0.5661 | 1.51680 / 64.20 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.62654E-03 | -2.26951E-04 | 7.18615E-05 |
| 19 | 0 | 3.09998E-02 | -1.20857E-02 | 2.53168E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 2.0339 | mm | 0.0081 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 4.76779 | mm | 0.0191 | printed | Table 2 in text.md |
| bf_1 | back focal distance | position 1 | 0.424 | mm | 0.02 | printed | Table 2 in text.md |
| bf_2 | back focal distance | position 2 | 0.424 | mm | 0.02 | printed | Table 2 in text.md |
| bf_3 | back focal distance | position 3 | 0.424 | mm | 0.02 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- The patent prints K = 1 for a sphere. That is K = 0 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
