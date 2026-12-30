# Endoscope objective, 7 elements, 1 mm, f/3.03

- lens: US4806001A/embodiment-17
- source: US4806001A
- example: Embodiment 17 in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.03
- half_field_deg: 49.995
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.03, with a half field of
49.995 degrees.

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
- Half field: 49.995 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.0105 | 0.3592 | 1.883 / 40.78 | element 1 |
| 2 | 0.8194 | 0.7184 | air | asphere |
| 3 | 9.2577 | 0.3592 | 1.53172 / 48.9 | element 2 |
| 4 | -30.2947 | 0.3879 | air |  |
| 5 | 2.6624 | 0.5029 | 1.72825 / 28.46 | element 3 |
| 6 | -3.7679 | 0.1252 | air |  |
| 7 | infinity | 0.274 | air | stop |
| 8 | 4.8937 | 0.6552 | 1.58913 / 60.97 | element 4 |
| 9 | -0.8923 | 0.2874 | 1.80518 / 25.43 | element 5 |
| 10 | -1.5847 | 0.1901 | air |  |
| 11 | 2.5445 | 0.5029 | 1.6583 / 57.33 | element 6 |
| 12 | -34.1731 | 0.3 | air |  |
| 13 | -1.3263 | 0.2514 | 1.80518 / 25.43 | element 7 |
| 14 | -7.545 | 0.3471 | air | asphere |
| 15 | infinity | 0.7184 | 1.54869 / 45.55 |  |
| 16 | infinity | -0.09920753 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1 | 5.1666E-02 | 1.371E-01 |
| 14 | -1 | 1.7323E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.1466 for the height of the image at 49.995 degrees. The calculated height
  is 1.0852 for an object at infinity and 1.1512 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
