# Fisheye lens, 5 elements, 1.48 mm, f/2.4

- lens: US7502180B2/example-3
- source: US7502180B2
- example: Example 3, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.48
- f_number: 2.4
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with a view of 182 degrees by Olympus Imaging Corp. from the patent "Image-formation
optical system and imaging system using the same", for cars, surveillance and small cameras. It has
5 elements, a low-pass filter and a cover glass. The focal length is 1.48 mm at f/2.4, with a half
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
| 1 | 14.652 | 1 | 1.83400 / 37.20 | element 1 |
| 2 | 2.945 | 3.84 | air |  |
| 3 | -4.9 | 5 | 1.84666 / 23.80 | element 2 |
| 4 | -7.2 | 7.29 | air |  |
| 5 | infinity | 2.16 | air | stop |
| 6 | 3.023 | 2.41 | 1.51633 / 64.14 | element 3 |
| 7 | -5.915 | 0.75 | air |  |
| 8 | -2.749 | 1 | 1.84666 / 23.80 | element 4 |
| 9 | 23.874 | 0.2 | air |  |
| 10 | 3.881 | 1.55 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -4.097 | 0.73 | air | asphere |
| 12 | infinity | 2.5 | 1.54771 / 62.84 | low-pass filter |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -11.6715 | 1.31766E-02 | -3.56204E-03 | 1.563E-04 | 3.28622E-05 |
| 11 | 0.8832 | 1.4234E-03 | 1.80518E-03 | -4.80072E-04 | 4.08437E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.00592 | printed | lens table of Example 3, in the text before the tables, |
| bf | image distance | behind the cover glass | 0.5 | mm | 0.05 | printed | last space of the lens table |
| f1_over_f | focal length of the first lens divided by that of the whole lens |  | -3.10727 |  | 0.0124 | printed | condition (7), example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 is printed with the glass 1.54771 / 62.84 of the low-pass filter. With it the lens is
  not sharp (focal length 1.390 mm, focus -0.04 mm behind the cover glass). With the glass 1.51633 /
  64.14 of the cover glass the printed ratio of focal lengths (7) follows to four digits and the
  lens is as sharp as example 1. That glass is used here, in examples 2 and 3 alike.
- A10 of surface 10 is printed as 3.28622 x 10^-4. With it the rays 45 degrees off the axis miss
  each other by more than 0.1 mm. With 10^-5 the blur falls to a few thousandths of a mm there, as
  in the other examples, so 10^-5 is used. A8 of surface 10 (1.563 x 10^-4) is the same as in
  example 2 and may be copied from it: beyond 75 degrees the picture is less sharp than in example
  2. It is left as printed.
- Field: image height from the last row of the lens table, 1.84 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
