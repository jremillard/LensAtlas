# Fisheye lens, 5 elements, 1.229 mm, f/2.4

- lens: US7502180B2/example-2
- source: US7502180B2
- example: Example 2, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.229
- f_number: 2.4
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with a view of 182 degrees by Olympus Imaging Corp. from the patent "Image-formation
optical system and imaging system using the same", for cars, surveillance and small cameras. It has
5 elements, a low-pass filter and a cover glass. The focal length is 1.229 mm at f/2.4, with a half
field of 91 degrees.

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
- Half field: 91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.343 | 1 | 1.88300 / 40.80 | element 1 |
| 2 | 1.782 | 2.66 | air |  |
| 3 | -4.389 | 3 | 1.92286 / 18.90 | element 2 |
| 4 | -4.012 | 1.5 | air |  |
| 5 | infinity | 0.25 | air | stop |
| 6 | 7.081 | 1.2 | 1.51633 / 64.14 | element 3 |
| 7 | -2.463 | 0.2 | air |  |
| 8 | -2.538 | 1 | 1.92286 / 18.90 | element 4 |
| 9 | -158.015 | 0.2 | air |  |
| 10 | 3.505 | 2.8 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -2.393 | 0.2 | air | asphere |
| 12 | infinity | 2.5 | 1.54771 / 62.84 | low-pass filter |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -4.617 | -9.49294E-04 | 1.14267E-03 | 1.563E-04 | -2.55739E-05 |
| 11 | -0.7362 | 5.9748E-03 | 7.06325E-04 | -1.70964E-04 | 5.4516E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance | behind the cover glass | 0.5 | mm | 0.05 | printed | last space of the lens table |
| f1_over_f | focal length of the first lens divided by that of the whole lens |  | -2.24803 |  | 0.00899 | printed | condition (7), example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 is printed with the glass 1.54771 / 62.84 of the low-pass filter. With it the lens is
  not sharp (focal length 1.206 mm, focus 0.29 mm behind the cover glass). With the glass 1.51633 /
  64.14 of the cover glass the printed ratio of focal lengths (7) follows to four digits and the
  lens is as sharp as example 1. That glass is used here, in examples 2 and 3 alike.
- The text gives a focal length of 1.48 mm, which is that of example 3. The printed ratio of the
  focal length of the first lens to that of the whole lens, -2.24803, gives 1.229 mm. That value is
  in the header.
- Field: image height from the last row of the lens table, 1.806 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
