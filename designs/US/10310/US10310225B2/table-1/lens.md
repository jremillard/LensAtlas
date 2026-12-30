# Fisheye lens, 8 elements, 1.8288 mm, f/2

- lens: US10310225B2/table-1
- source: US10310225B2
- example: Table 1, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8288
- f_number: 2
- half_field_deg: 87.15
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by AOE Optronics from the patent "Wide-angle lens". It has 8 elements with 4 aspheric
surfaces. The focal length is 1.8288 mm at f/2, with a half field of 87.15 degrees.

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
- Half field: 87.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.703 | 1.8 | 1.744 / 44.9 |  |
| 2 | 3.386 | 2.206 | air |  |
| 3 | -10.216 | 0.882 | 1.589 / 61.2 | asphere |
| 4 | 2.508 | 1.246 | air | asphere |
| 5 | 5.349 | 1.878 | 1.76 / 40.0 |  |
| 6 | -15.141 | 0.882 | air |  |
| 7 | infinity | 0.05 | air | stop |
| 8 | 6.364 | 0.544 | 1.652 / 58.6 |  |
| 9 | 2.897 | 1.28 | 1.584 / 59.7 |  |
| 10 | -6.333 | 0.1 | air |  |
| 11 | 6.233 | 1.788 | 1.61 / 60.2 |  |
| 12 | -3.32 | 0.606 | 1.847 / 23.8 |  |
| 13 | 7.624 | 0.318 | air |  |
| 14 | 3.947 | 1.467 | 1.589 / 61.2 | asphere |
| 15 | -7.986 | 0.286 | air | asphere |
| 16 | infinity | 0.735 | 1.517 / 64.2 | plane plate |
| 17 | infinity | 1.557 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.1603E-03 | -1.9878E-04 | 3.0145E-05 | 0 |
| 4 | 0 | 3.3354E-03 | -8.4488E-04 | 0 | 0 |
| 14 | 0 | -8.0174E-03 | 9.7297E-04 | -1.5844E-05 | 7.8031E-06 |
| 15 | 0 | 3.0288E-03 | 2.4577E-04 | -4.3679E-05 | 1.4055E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8288 | mm | 0.00732 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
