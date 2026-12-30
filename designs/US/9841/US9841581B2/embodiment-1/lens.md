# Fisheye lens, 5 elements, 1.5422 mm, f/2.1

- lens: US9841581B2/embodiment-1
- source: US9841581B2
- example: Embodiment 1, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5422
- f_number: 2.1
- half_field_deg: 68
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Kolen from the patent "Photographic lens optical system". It has 5 elements with 6
aspheric surfaces. The focal length is 1.5422 mm at f/2.1, with a half field of 68 degrees.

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
- Half field: 68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.2011 | 0.6 | 1.622994 / 58.12 |  |
| 2 | 3.1 | 1.427 | air |  |
| 3 | 9.7705 | 1.483 | 1.5099 / 56.50 | asphere |
| 4 | 3.2208 | 3.216 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | 3.3549 | 2.655 | 1.5441 / 56.10 | asphere |
| 7 | -1.2331 | 0.1 | air | asphere |
| 8 | 29.5852 | 0.4 | 1.6425 / 22.50 | asphere |
| 9 | 1.156 | 0.15 | air | asphere |
| 10 | 3.6726 | 2.129 | 1.7725 / 49.62 |  |
| 11 | -8.9832 | 0 | air |  |
| 12 | infinity | 0.3 | 1.5168 / 64.17 | plane plate |
| 13 | infinity | 2.04 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 12.386 | 2.8996E-02 | -3.0818E-03 | 4.0087E-04 | 0 |
| 4 | -0.53029 | 5.5534E-02 | -2.7758E-03 | 1.917E-03 | 4.5883E-04 |
| 6 | -0.22667 | -1.6172E-03 | -4.302E-03 | 6.8924E-04 | -8.9211E-04 |
| 7 | -5.9759 | -5.955E-02 | 1.4737E-02 | -4.1508E-03 | 4.517E-04 |
| 8 | 110 | -1.136E-01 | 2.964E-02 | -1.1529E-02 | 2.4842E-03 |
| 9 | -6.1389 | -3.101E-02 | 1.2549E-02 | -2.4223E-03 | 3.4742E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5422 | mm | 0.00617 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Behind the plate the table prints 0.04 mm and, in the row of the image, the back focal length.
  Their sum is the last thickness here.
- The table was read by an AI from the text of the patent and traced before it was taken.
