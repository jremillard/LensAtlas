# Phone camera lens, 2 elements, 3.645 mm, f/2.88

- lens: US6885508B2/example-1
- source: US6885508B2
- example: Example 1, FIG. 5
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.645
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
| 1 | infinity | 0.05 | air | stop |
| 2 | 1.584 | 0.88 | 1.53040 / 56.0 | asphere |
| 3 | 2.938 | 1.34 | air | asphere |
| 4 | 2.534 | 1.04 | 1.53040 / 56.0 | asphere |
| 5 | 5.981 | 1.264 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.53874 | 2.0615E-02 | 4.1166E-02 | -2.9389E-02 | -3.8763E-02 | 6.3916E-02 |
| 3 | 7.7203 | 1.0376E-03 | 5.3146E-02 | -3.76E-02 | -2.6475E-02 | 1.7524E-02 |
| 4 | -10.53 | 2.8711E-02 | -2.1813E-02 | -5.9831E-04 | 3.2423E-03 | -7.8812E-04 |
| 5 | -0.38181 | 1.7859E-02 | -2.205E-02 | 3.5122E-03 | 1.5957E-04 | -8.8692E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.645 | mm | 0.0146 | printed | TABLE 1 in text.md |
| bf | distance of the image | from the last surface | 1.264 | mm | 0.01 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is printed too: 2Y = 4.48 mm, the diagonal of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
