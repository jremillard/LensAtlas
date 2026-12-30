# Phone camera lens, 2 elements, 2.552 mm, f/2.88

- lens: US6885508B2/example-3
- source: US6885508B2
- example: Example 3, FIG. 9
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.552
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
| 2 | 0.924 | 0.6 | 1.53180 / 56.0 | asphere |
| 3 | 1.479 | 0.66 | air | asphere |
| 4 | 2.638 | 0.8 | 1.53180 / 56.0 | asphere |
| 5 | 8.748 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.51633 / 64.1 | cover glass or filter |
| 7 | infinity | 0.426 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.43068 | 1.0104E-01 | -2.214E+00 | 1.7451E+01 | -6.47E+01 | 8.598E+01 |
| 3 | 2.0193 | 4.776E-01 | -3.2991E+00 | 2.1545E+01 | -5.5312E+01 | 5.6733E+01 |
| 4 | -57.557 | 7.1078E-02 | -3.2538E-01 | 4.0762E-01 | -4.1069E-01 | 1.7689E-01 |
| 5 | -1878.5 | 8.2258E-02 | -2.3147E-01 | 1.7029E-01 | -7.6584E-02 | 1.1578E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.552 | mm | 0.0102 | printed | TABLE 5 in text.md |
| bf | distance of the image | from the last surface | 0.426 | mm | 0.01 | printed | TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is printed too: 2Y = 3.04 mm, the diagonal of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
