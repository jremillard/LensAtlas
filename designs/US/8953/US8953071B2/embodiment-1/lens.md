# Camera lens for a curved image sensor, 36.2 mm, f/1.86

- lens: US8953071B2/embodiment-1
- source: US8953071B2
- example: Embodiment 1, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.2
- f_number: 1.86
- half_field_deg: 31.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony for an image sensor that is curved like a bowl, with a radius of 70 mm. The
curved image lets the lens do with few elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.75 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -70, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.762 | 3.86 | 1.88202 / 37.221 | element 1, asphere |
| 2 | 84.898 | 1.464 | 1.84666 / 23.780 | element 2 |
| 3 | 32.429 | 3.2 | air |  |
| 4 | infinity | 3.6 | air | stop |
| 5 | -46.876 | 3.25 | 1.82115 / 24.058 | element 3, asphere |
| 6 | -800 | 0.3 | air | asphere |
| 7 | -124.049 | 4.756 | 1.59201 / 67.023 | element 4, asphere |
| 8 | -14.961 | 25.757 | air | asphere |
| 9 | infinity | 1 | 1.51680 / 64.200 | filter |
| 10 | infinity | 4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.94653E-06 | 7.27109E-10 | 2.06435E-10 |
| 5 | 0 | -1.81306E-04 | -1.92452E-07 | -1.79868E-09 |
| 6 | 0 | -1.58428E-04 | 6.15336E-07 | -1.8609E-09 |
| 7 | 0 | -6.83309E-05 | 7.28888E-07 | -2.88958E-09 |
| 8 | 0 | -4.40698E-07 | 1.21284E-07 | 2.62575E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.2 | mm | 0.145 | printed | table 2 |
| bf | paraxial image distance from the last surface |  | 4 | mm | 0.062 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
