# Fisheye lens, 8 elements, 1.8287 mm, f/2

- lens: US10310225B2/table-3
- source: US10310225B2
- example: Table 3, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8287
- f_number: 2
- half_field_deg: 86.95
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by AOE Optronics from the patent "Wide-angle lens". It has 8 elements with 4 aspheric
surfaces. The focal length is 1.8287 mm at f/2, with a half field of 86.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 86.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15 | 2.344 | 1.883 / 40.8 |  |
| 2 | 3.008 | 1.804 | air |  |
| 3 | -679.159 | 0.698 | 1.589 / 61.2 | asphere |
| 4 | 2.294 | 0.77 | air | asphere |
| 5 | 7.789 | 3.401 | 1.762 / 40.1 |  |
| 6 | -10.972 | 0.442 | air |  |
| 7 | infinity | 0.03 | air | stop |
| 8 | 16.323 | 0.57 | 1.847 / 23.8 |  |
| 9 | -92.877 | 0.801 | 1.652 / 58.6 |  |
| 10 | -4.447 | 0.142 | air |  |
| 11 | 5.147 | 1.783 | 1.652 / 58.6 |  |
| 12 | -3.076 | 0.651 | 1.847 / 23.8 |  |
| 13 | 4.618 | 0.565 | air |  |
| 14 | 4.287 | 1.498 | 1.589 / 61.2 | asphere |
| 15 | -8.058 | 0.21 | air | asphere |
| 16 | infinity | 0.735 | 1.517 / 64.2 | plane plate |
| 17 | infinity | 1.555 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.3625E-03 | -2.0832E-04 | 2.8946E-05 | 0 |
| 4 | 0 | 8.3944E-04 | -9.3422E-04 | 0 | 0 |
| 14 | 0 | -5.5881E-03 | 4.7333E-04 | -4.8507E-05 | -5.9414E-06 |
| 15 | 0 | 1.3449E-03 | 2.2376E-04 | 3.3059E-05 | -7.0132E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8287 | mm | 0.00731 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
