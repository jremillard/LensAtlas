# Diffractive lens, 1 element, 34.97 mm, f/10

- lens: US6034819A/example-4
- source: US6034819A
- example: Example 4 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.97
- f_number: 10
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Diffractive optical element both
surfaces of which comprise diffractive surfaces". It has 1 elements and 2 aspheric surfaces. The
focal length is 34.97 mm at f/10, with a half field of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air | stop |
| 2 | -9.41405 | 0 | 1001 / -3.45 | diffractive layer, asphere |
| 3 | -9.41434 | 3 | 1.58423 / 30.49 | element 1 |
| 4 | -7.54447 | 0 | 1001 / -3.45 | diffractive layer |
| 5 | -7.54412 | 39.43 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.4353E-07 | -2.2464E-07 | 8.1057E-08 | -9.4824E-09 |
| 5 | 0 | -5.1609E-08 | -2.6784E-08 | 2.8376E-09 | -1.4246E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.97 | mm | 0.1049 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 39.43 | mm | 0.15 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive lens on both faces of one plastic lens. The patent describes each diffractive face as
  a layer without thickness and with the very high index 1001 (d line) or 1533 (900 nm): the small
  difference between the two radii gives the bending by the rings. The dispersion of the layer is
  that of diffraction (Abbe number -3.45).
- The back focal length comes out as 39.29 mm, printed 39.43 mm. A change of one in the last printed
  digit of a radius moves it by this much.
- The table was read by an AI from the text of the patent and traced before it was taken.
