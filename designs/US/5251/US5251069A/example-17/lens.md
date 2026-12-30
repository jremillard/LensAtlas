# Small lens for an image sensor, 2 elements, 2.43 mm, f/4

- lens: US5251069A/example-17
- source: US5251069A
- example: Example 17, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 4.0
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: AI

## Description

A very small wide-angle lens by Asahi Kogaku (Pentax) for an image sensor: a negative front lens and
a thick positive lens, with a cover glass behind them. The light meets the image almost at a right
angle. 2 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.236 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.091 | 1 | 1.54510 / 54.3 | element 1, asphere |
| 2 | 2.35 | 3.708 | air | asphere |
| 3 | 2.219 | 4.964 | 1.54510 / 54.3 | element 2, asphere |
| 4 | -4.684 | 0.5 | air |  |
| 5 | infinity | 0.7 | 1.51633 / 64.1 | cover glass |
| 6 | infinity | 2.8295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.0154 | 1.23166E-02 | -7.90303E-04 | 2.65373E-05 |
| 2 | -0.1522 | -9.90593E-03 | 4.15368E-03 | -5.62239E-04 |
| 3 | -0.9382 | -9.17848E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.0097 | printed | Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
