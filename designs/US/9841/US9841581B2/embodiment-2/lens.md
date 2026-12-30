# Fisheye lens, 5 elements, 1.4568 mm, f/2.07

- lens: US9841581B2/embodiment-2
- source: US9841581B2
- example: Embodiment 2, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4568
- f_number: 2.07
- half_field_deg: 68
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Kolen from the patent "Photographic lens optical system". It has 5 elements with 6
aspheric surfaces. The focal length is 1.4568 mm at f/2.07, with a half field of 68 degrees.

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
| 1 | 64.5 | 0.6 | 1.58913 / 61.25 |  |
| 2 | 3.2 | 1.525 | air |  |
| 3 | -39.728 | 1.405 | 1.5099 / 56.50 | asphere |
| 4 | 4.488 | 3.337 | air | asphere |
| 5 | infinity | 0.35 | air | stop |
| 6 | 3.188 | 2.75 | 1.5441 / 56.10 | asphere |
| 7 | -1.162 | 0.1 | air | asphere |
| 8 | 22.179 | 0.3 | 1.651 / 21.50 | asphere |
| 9 | 1.089 | 0.15 | air | asphere |
| 10 | 3.8 | 2.16 | 1.7725 / 49.62 |  |
| 11 | -7 | 0 | air |  |
| 12 | infinity | 0.3 | 1.5168 / 64.17 | plane plate |
| 13 | infinity | 2.022 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -266032 | 3.8034E-02 | -4.01237E-03 | 4.4898E-04 | 0 |
| 4 | -3.472332829 | 7.062E-02 | -5.1622E-03 | 2.4905E-03 | 3.3815E-04 |
| 6 | 0.076086 | -1.4516E-03 | 1.0809E-03 | -3.9852E-03 | 1.695E-03 |
| 7 | -7.2799 | -5.2119E-02 | 1.2587E-02 | -3.7234E-03 | 8.8435E-04 |
| 8 | 110 | -1.2005E-01 | 3.0743E-02 | -1.2417E-02 | 3.4237E-03 |
| 9 | -6.94357 | -3.675E-02 | 1.4447E-02 | -2.66E-03 | 4.09E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4568 | mm | 0.00583 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Behind the plate the table prints 0.04 mm and, in the row of the image, the back focal length.
  Their sum is the last thickness here.
- The table was read by an AI from the text of the patent and traced before it was taken.
