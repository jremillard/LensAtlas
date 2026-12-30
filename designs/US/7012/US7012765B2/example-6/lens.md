# Camera lens, 4 elements, 4.65 mm, f/4.12

- lens: US7012765B2/example-6
- source: US7012765B2
- example: Example 6, table 6 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 4.12
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.65 mm at f/4.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.958 | 1.29 | 1.5318 / 56 | element 1, asphere |
| 2 | -1.561 | 0.68 | air | asphere |
| 3 | -0.936 | 0.65 | 1.583 / 30 | element 2, asphere |
| 4 | -3.276 | 0.13 | air | asphere |
| 5 | -2.812 | 1.06 | 1.5318 / 56 | element 3, asphere |
| 6 | -1.418 | 0.1 | air | asphere |
| 7 | 5.234 | 1.2 | 1.5318 / 56 | element 4, asphere |
| 8 | 2.997 | 0.6 | air | asphere |
| 9 | infinity | 0.47 | 1.5488 / 67 | plate |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 12 | infinity | 0.822 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 84.3399 | -7.3588E-02 | -2.6121E-02 | -6.9064E-02 | 0 | 0 |
| 2 | 0.27273 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.8031 | 8.3941E-02 | 7.1412E-03 | 2.7702E-03 | 0 | 0 |
| 4 | -87.9412 | 0 | 0 | 0 | 0 | 0 |
| 5 | -61.3808 | 0 | 0 | 0 | 0 | 0 |
| 6 | -3.09641 | -4.6894E-02 | 2.4428E-02 | -4.1873E-03 | 1.9848E-04 | 2.373E-05 |
| 7 | 2.91078 | -3.7084E-02 | 4.2812E-03 | -1.1032E-03 | 1.301E-04 | -3.0742E-05 |
| 8 | -13.8677 | -3.2755E-02 | 4.261E-03 | -4.3907E-04 | -7.2594E-06 | 1.9929E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | Example 6, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and focal length are from Table 10; the text gives no value for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
