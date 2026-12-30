# Wide-angle camera lens, 7 elements, 1.32 mm, f/2, field 195 degrees

- lens: US10634885B2/embodiment-1
- source: US10634885B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.32
- f_number: 2.0
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens of plastic and glass lenses by Nidec Sankyo, for cameras in cars. The last two lenses
are cemented.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.0 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.2 | 1.3 | 1.834 / 42.7 |  |
| 2 | 3.79 | 1.34 | air |  |
| 3 | 13.1 | 0.6 | 1.531 / 55.8 | asphere |
| 4 | 1.73 | 1.74 | air | asphere |
| 5 | -2.07 | 0.5 | 1.531 / 55.8 | asphere |
| 6 | -6 | 0.1 | air | asphere |
| 7 | 8 | 1.67 | 1.806 / 40.7 |  |
| 8 | -4.5 | 0.1 | air |  |
| 9 | infinity | 0.14 | air | stop |
| 10 | 3.317 | 0.71 | 1.584 / 30.2 | asphere |
| 11 | -7.91 | 0.3 | air | asphere |
| 12 | 22.7 | 0.6 | 1.635 / 24.0 | asphere |
| 13 | 0.8 | 3.01 | 1.531 / 55.8 | asphere |
| 14 | -2.264 | 1.015 | air | asphere |
| 15 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 16 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.9E-03 | 3.75E-04 | -3.25E-06 | 0 |
| 4 | 0.1 | -1.5E-02 | 1.875E-04 | -1.235E-03 | 0 |
| 5 | 0 | -8E-03 | 1E-02 | -1.41E-03 | 0 |
| 6 | -0.15 | -7.7E-03 | 9.06E-03 | -1.29E-03 | 0 |
| 10 | 0 | -5.02E-03 | 4.29E-03 | 0 | 0 |
| 11 | 0 | 1.3E-02 | -2.96E-03 | 1.4E-03 | 0 |
| 12 | 0 | -1.1E-02 | -4.61E-03 | 5.21E-04 | 3.79E-05 |
| 13 | -1 | -4E-02 | 3.26E-03 | 1.09E-03 | -6.9E-05 |
| 14 | -2.1 | 9.39E-03 | -1.47E-03 | 4.92E-05 | 2.55E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.32 | mm | 0.00528 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 14 is printed as -21. With -2.1 the rays of all field angles meet
  within a few micrometers; with -21 the image is blurred by 0.05 mm even near the axis. So -2.1 is
  used.
- The table was read by an AI from the text of the patent and traced before it was taken.
