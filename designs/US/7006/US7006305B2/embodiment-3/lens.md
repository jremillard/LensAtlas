# Camera lens, 3 elements, 4.5 mm, f/2.8

- lens: US7006305B2/embodiment-3
- source: US7006305B2
- example: Embodiment 3, numerical data 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
instrument using the same". It has 3 elements and 6 aspheric surfaces. The focal length is 4.5 mm at
f/2.8, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.04 | 1.06 | 1.5256 / 56.4 | element 1, asphere |
| 2 | 5.6 | 0.46 | air | asphere |
| 3 | infinity | 0.66 | air | stop |
| 4 | -1.36 | 1.22 | 1.5256 / 56.4 | element 2, asphere |
| 5 | -0.97 | 0.1 | air | asphere |
| 6 | -58.12 | 1.45 | 1.5839 / 30.2 | element 3, asphere |
| 7 | 2.94 | 0.14 | air | asphere |
| 8 | infinity | 1.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.3524 | 3.8084E-04 | 5.327E-04 |
| 2 | 2.9258 | 5.6408E-03 | 0 |
| 4 | 0.82622 | -9.7733E-02 | 1.4302E-02 |
| 5 | -0.72104 | 3.7885E-02 | -2.0112E-02 |
| 6 | 576.89 | 3.4088E-03 | 0 |
| 7 | -16.741 | -2.4078E-02 | 1.3122E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.018 | printed | Embodiment 3, numerical data 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.51 | mm | 0.1 | printed | Embodiment 3, numerical data 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K of surface 7 is printed as -1.6741 x 10^-1; 10^1 is used, the size in the three other
  embodiments (-13.3, -15.2, -11.9): the light spot at 1.5 mm height falls from 75 to 4 micrometers.
- The focal length is printed with two digits after rounding; the table gives a slightly different
  value.
- The table was read by an AI from the text of the patent and traced before it was taken.
