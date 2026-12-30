# Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 1

- lens: US5796528A/example-1
- source: US5796528A
- example: Example 1 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 2.79
- half_field_deg: 32.65
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 5
elements and 1 aspheric surface. The focal length is 5.15 mm at f/2.79, with a half field of 32.65
degrees.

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
- Half field: 32.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8851 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 336.9061 | 0.25 | air |  |
| 3 | 9.0262 | 0.75 | 1.57501 / 41.49 | element 2 |
| 4 | 2.5636 | 4.9923 | air |  |
| 5 | infinity | 2.8885 | air | stop |
| 6 | -10.6871 | 2.5116 | 1.56384 / 60.7 | element 3 |
| 7 | -5.4539 | 0.3493 | air | asphere |
| 8 | 9.1827 | 5.7 | 1.56384 / 60.7 | element 4 |
| 9 | -4.8522 | 0.85 | 1.84666 / 23.78 | element 5 |
| 10 | -8.4474 | 1.5 | air |  |
| 11 | infinity | 1.6 | 1.51633 / 64.15 | glass plate |
| 12 | infinity | 2.3 | 1.54771 / 62.84 | glass plate |
| 13 | infinity | 1.5 | air |  |
| 14 | infinity | 0.75 | 1.48749 / 70.21 | glass plate |
| 15 | infinity | 1.198682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.5592E-06 | 2.8708E-05 | 1.0675E-05 | -9.2566E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
