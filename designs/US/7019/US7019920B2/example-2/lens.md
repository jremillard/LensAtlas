# Phone camera lens, 2 elements, 2.11 mm, f/2.78

- lens: US7019920B2/example-2
- source: US7019920B2
- example: Example 2, FIG. 3
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.78
- half_field_deg: 32.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very small lens of two plastic elements for the camera of a mobile phone, with the stop in front
and a flat glass over the sensor. By Olympus, from the patent "Image-formation optical system, and
imaging system incorporating the same".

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
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | air | stop |
| 2 | 1.08 | 0.6 | 1.52542 / 55.78 | asphere |
| 3 | 0.872 | 0.16 | air | asphere |
| 4 | 0.872 | 0.7 | 1.52542 / 55.78 | asphere |
| 5 | 22.968 | 0.5 | air | asphere |
| 6 | infinity | 0.7 | 1.51633 / 64.14 | cover glass |
| 7 | infinity | 0.275692 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -9.586 | 5.5244E-01 | -3.82047E-01 | 0 | 0 |
| 3 | 0 | -8.93098E-01 | 1.46738E+00 | -1.41918E+00 | 0 |
| 4 | -0.966 | -3.08689E-01 | 4.08271E-01 | -3.04827E-01 | 0 |
| 5 | 0 | 3.40201E-01 | -1.23074E-01 | -3.72971E-02 | -4.13645E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | text for Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
