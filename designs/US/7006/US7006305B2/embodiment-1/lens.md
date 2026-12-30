# Camera lens, 3 elements, 4.6 mm, f/2.8

- lens: US7006305B2/embodiment-1
- source: US7006305B2
- example: Embodiment 1, numerical data 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
instrument using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 4.6 mm at
f/2.8, with a half field of 31 degrees.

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
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.32 | 1.12 | 1.5163 / 64.1 | element 1, asphere |
| 2 | 8.55 | 0.44 | air |  |
| 3 | infinity | 0.77 | air | stop |
| 4 | -1.8 | 1.55 | 1.5891 / 61.2 | element 2, asphere |
| 5 | -1.14 | 0.22 | air | asphere |
| 6 | -23.77 | 1.26 | 1.5839 / 30.2 | element 3, asphere |
| 7 | 2.7 | 1.66 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.021257 | 2.4932E-03 | 7.0861E-04 |
| 4 | 1.3698 | -7.3856E-02 | 0 |
| 5 | -0.83219 | 2.7759E-02 | -1.4018E-02 |
| 6 | 76.623 | 4.3204E-03 | 0 |
| 7 | -13.298 | -1.5317E-02 | 6.0974E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.0184 | printed | Embodiment 1, numerical data 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.66 | mm | 0.1 | printed | Embodiment 1, numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed with two digits after rounding; the table gives a slightly different
  value.
- The coefficients of surface 5 are printed with 10^2 instead of 10^-2 (the minus sign of the
  exponent is missing); with 10^2 the light does not come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
