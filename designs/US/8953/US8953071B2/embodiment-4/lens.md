# Camera lens for a curved image sensor, 29.96 mm, f/2.06

- lens: US8953071B2/embodiment-4
- source: US8953071B2
- example: Embodiment 4, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.96
- f_number: 2.06
- half_field_deg: 37.44
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony for an image sensor that is curved like a bowl, with a radius of 120 mm. The
curved image lets the lens do with few elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.44 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -120, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.184 | 1.4 | 1.55332 / 71.685 | element 1, asphere |
| 2 | 19.37 | 23.305 | air | asphere |
| 3 | 30.751 | 5.35 | 1.80139 / 45.450 | element 2, asphere |
| 4 | -59.549 | 1.69 | air | asphere |
| 5 | infinity | 1.5 | air | stop |
| 6 | -59.896 | 1.4 | 1.74077 / 27.761 | element 3 |
| 7 | 24.158 | 1.029 | air |  |
| 8 | 35.787 | 3.971 | 1.61881 / 63.855 | element 4 |
| 9 | -27.363 | 29.486 | air | asphere |
| 10 | infinity | 1 | 1.51680 / 64.200 | filter |
| 11 | infinity | 3.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.20152E-05 | -1.53053E-07 | 4.06156E-10 | -5.1963E-13 |
| 2 | 0 | 4.66676E-05 | -4.34099E-08 | -6.64566E-11 | 2.56394E-12 |
| 3 | 0 | -5.13762E-06 | -1.09407E-08 | -7.46311E-11 | 0 |
| 4 | 0 | -5.35092E-06 | -1.068E-08 | -1.87505E-11 | 0 |
| 9 | 0 | 1.29402E-05 | 1.0305E-08 | -1.44274E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.96 | mm | 0.12 | printed | table 11 |
| bf | paraxial image distance from the last surface |  | 3.7 | mm | 0.034 | printed | table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
