# Small camera lens, 4 elements, 4.34 mm, f/2

- lens: US7009784B2/embodiment-4
- source: US7009784B2
- example: Numerical data 4
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.34
- f_number: 2.0
- half_field_deg: 34.0
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens of four elements for digital cameras and mobile phones. The stop lies between the first
and the second one. By Olympus, from the patent "Imaging optical system and electronic apparatus
using the same".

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30 | 0.6 | 1.5831 / 56.4 | asphere |
| 2 | -3.39 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 6.47 | 0.63 | 1.5256 / 56.4 | asphere |
| 5 | -118.66 | 1.17 | air | asphere |
| 6 | -0.67 | 0.5 | 1.5839 / 30.2 | asphere |
| 7 | -1.15 | 0.05 | air | asphere |
| 8 | 2.34 | 2 | 1.5256 / 56.4 | asphere |
| 9 | 146.49 | 1.87 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.030461 | -5.7968E-02 | -5.0086E-03 | 0 |
| 2 | 1.2822 | -3.253E-02 | 6.5877E-04 | 0 |
| 4 | -11.766 | 2.5497E-02 | -1.1011E-02 | 0 |
| 5 | 0 | -1.3653E-02 | -2.4989E-02 | 2.5114E-03 |
| 6 | -0.8742 | 2.4172E-01 | -3.1173E-02 | 1.1131E-02 |
| 7 | -0.6172 | 8.6272E-02 | 2.573E-02 | 1.2117E-04 |
| 8 | -8.9329 | 1.3227E-03 | -7.7576E-05 | 0 |
| 9 | -0 | -4.8201E-04 | -3.6677E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.34 | mm | 0.0174 | printed | text before numerical data 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is printed too: 3 mm.
- The focal length calculated from the table is 4.556, 5 % above the printed 4.34. The radii have
  only two or three digits.
- **Doubtful values:** at the full aperture the rays spread over 0.08 mm on the axis and 0.15 mm at the
  edge of the field, more than in the first and third embodiments. With the focal length 5 % off,
  one number of the table is probably misprinted. No single change was found that repairs both.
- The table was read by an AI from the text of the patent and traced before it was taken.
