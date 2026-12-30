# Wide-angle lens, 9 elements, 1.726 mm, f/2

- lens: US10203487B2/example-1
- source: US10203487B2
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.726
- f_number: 2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Seiko Epson from the patent "Imaging lens system, imaging apparatus and
projector". It has 9 elements with 3 aspheric surfaces. The focal length is 1.726 mm at f/2, with a
half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.365 | 1 | 1.816 / 46.62 |  |
| 2 | 7.127 | 2.687 | air |  |
| 3 | 12.942 | 0.9 | 1.816 / 46.62 |  |
| 4 | 6.256 | 1.951 | air |  |
| 5 | 20.963 | 0.8 | 1.8061 / 40.93 |  |
| 6 | 5.569 | 2.103 | air |  |
| 7 | -25.048 | 0.9 | 1.83481 / 42.72 |  |
| 8 | 7.323 | 3.5 | 1.82115 / 24.06 |  |
| 9 | -7.101 | 3.056 | air | asphere |
| 10 | 33.957 | 1.544 | 1.56883 / 56.36 |  |
| 11 | -6.554 | 0 | air |  |
| 12 | infinity | 0.812 | air | stop |
| 13 | -4.737 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 6 | 2.147 | 1.618 / 63.33 |  |
| 15 | -5.448 | 0.1 | air |  |
| 16 | 12.972 | 2.8 | 1.59201 / 67.02 | asphere |
| 17 | -4.762 | 1 | air | asphere |
| 18 | infinity | 1.8 | 1.51633 / 64.14 | plane plate |
| 19 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | -1.0434 | 1.6161E-04 | -1.0469E-05 |
| 16 | -0.987 | -1.9356E-03 | 0 |
| 17 | 0 | 4.4369E-04 | 9.9655E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.726 | mm | 0.0069 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At 80 degrees the picture is less sharp than in the other examples (about 0.1 mm). No change of
  one digit or one sign cures it. The conic constant -0.987 of surface 16 is right: with it the
  image heights agree with the distortion in table 12 of the patent (2.84 % at 60 degrees, 2.37 % at
  80 degrees). With -9.87 the lens would be sharper, but the distortion would be 2.3 % and 0.9 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
