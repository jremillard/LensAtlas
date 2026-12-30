# Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 7

- lens: US5796528A/example-7
- source: US5796528A
- example: Example 7 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.132
- f_number: 2.8
- half_field_deg: 32.74
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 5
elements and 1 aspheric surface. The focal length is 5.132 mm at f/2.8, with a half field of 32.74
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
- Half field: 32.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0488 | 0.75 | 1.51742 / 52.42 | element 1 |
| 2 | 3.9076 | 3.8 | air |  |
| 3 | -61.657 | 1.9 | 1.84666 / 23.78 | element 2 |
| 4 | -8.1908 | 2.3854 | air |  |
| 5 | infinity | 1.2569 | air | stop |
| 6 | -5.3626 | 0.8 | 1.84666 / 23.78 | element 3 |
| 7 | 14 | 3 | 1.72916 / 54.68 | element 4 |
| 8 | -5.523 | 0.2 | air |  |
| 9 | 17.1996 | 3.2 | 1.56384 / 60.7 | element 5, asphere |
| 10 | -8.2837 | 1.5 | air |  |
| 11 | infinity | 1.6 | 1.51633 / 64.15 | glass plate |
| 12 | infinity | 2.3 | 1.54771 / 62.84 | glass plate |
| 13 | infinity | 1.5 | air |  |
| 14 | infinity | 0.75 | 1.48749 / 70.21 | glass plate |
| 15 | infinity | 1.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -8.11E-04 | 6.3995E-08 | -1.6766E-05 | 1.1751E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 1.214 | mm | 0.003 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints -8.110 x 10^4 for A4. 10^-4 is meant.
- The patent prints the focal length as 5 mm, rounded. The table gives 5.13 mm. The printed distance
  of the image agrees with the table within 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
