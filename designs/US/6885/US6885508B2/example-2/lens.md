# Phone camera lens, 2 elements, 3.697 mm, f/2.88

- lens: US6885508B2/example-2
- source: US6885508B2
- example: Example 2, FIG. 7
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.697
- f_number: 2.88
- half_field_deg: 31.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of two plastic elements for the camera of a mobile phone, with the stop in front. By Konica,
from the patent "Image pickup lens, image pickup unit and cellphone terminal equipped therewith".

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.233 | 0.7 | 1.53040 / 56.0 | asphere |
| 3 | 2.105 | 1.34 | air | asphere |
| 4 | 2.063 | 0.75 | 1.53040 / 56.0 | asphere |
| 5 | 2.015 | 0.48 | air | asphere |
| 6 | infinity | 0.3 | 1.51633 / 64.1 | cover glass or filter |
| 7 | infinity | 0.52 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.025343 | 4.6201E-02 | -2.149E-02 | 1.1767E-01 | -8.2221E-02 | -4.2229E-02 |
| 3 | 2.0997 | 1.2628E-01 | -7.4402E-03 | 1.0127E-01 | 5.4767E-01 | -4.9024E-01 |
| 4 | -7.0915 | -5.3446E-02 | -3.0395E-02 | 3.0512E-02 | -1.2492E-02 | 8.4636E-04 |
| 5 | -5.6539 | -7.0762E-02 | 1.334E-02 | -9.9594E-03 | 3.6269E-03 | -5.919E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.697 | mm | 0.0148 | printed | TABLE 3 in text.md |
| bf | distance of the image | from the last surface | 0.52 | mm | 0.01 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is printed too: 2Y = 4.48 mm, the diagonal of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
