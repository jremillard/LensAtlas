# Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 4

- lens: US5796528A/example-4
- source: US5796528A
- example: Example 4 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.131
- f_number: 2.8
- half_field_deg: 32.75
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 4
elements and 2 aspheric surfaces. The focal length is 5.131 mm at f/2.8, with a half field of 32.75
degrees.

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
- Half field: 32.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.3858 | 0.75 | 1.48749 / 70.21 | element 1, asphere |
| 2 | 2.2087 | 3.524 | air |  |
| 3 | infinity | 2.8368 | air | stop |
| 4 | -13.9329 | 2.2945 | 1.56384 / 60.7 | element 2 |
| 5 | -4.7666 | 0.3498 | air |  |
| 6 | 10.7164 | 5.6388 | 1.56384 / 60.7 | element 3, asphere |
| 7 | -3.9559 | 0.85 | 1.84666 / 23.78 | element 4 |
| 8 | -8.1556 | 1.5 | air |  |
| 9 | infinity | 1.6 | 1.51633 / 64.15 | glass plate |
| 10 | infinity | 2.3 | 1.54771 / 62.84 | glass plate |
| 11 | infinity | 1.5 | air |  |
| 12 | infinity | 0.75 | 1.48749 / 70.21 | glass plate |
| 13 | infinity | 1.2151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.1382E-06 | 1.9025E-04 | -1.0961E-06 | 0 |
| 6 | 0 | -1.6237E-04 | -1.7816E-05 | 5.6723E-06 | -1.8854E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 1.2151 | mm | 0.003 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length as 5 mm, rounded. The table gives 5.13 mm. The printed distance
  of the image agrees with the table within 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
