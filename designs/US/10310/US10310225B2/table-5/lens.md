# Fisheye lens, 8 elements, 1.8325 mm, f/2

- lens: US10310225B2/table-5
- source: US10310225B2
- example: Table 5, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8325
- f_number: 2
- half_field_deg: 87
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by AOE Optronics from the patent "Wide-angle lens". It has 8 elements with 4 aspheric
surfaces. The focal length is 1.8325 mm at f/2, with a half field of 87 degrees.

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
- Half field: 87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.857 | 1.893 | 1.883 / 40.8 |  |
| 2 | 3.537 | 2.465 | air |  |
| 3 | -9.352 | 1.146 | 1.589 / 61.2 | asphere |
| 4 | 3.21 | 1.045 | air | asphere |
| 5 | 6.193 | 1.64 | 1.762 / 40.1 |  |
| 6 | -9.786 | 2.189 | air |  |
| 7 | infinity | 0.03 | air | stop |
| 8 | 6.981 | 0.426 | 1.847 / 23.8 |  |
| 9 | 4.818 | 1.141 | 1.652 / 58.6 |  |
| 10 | -7.641 | 0.1 | air |  |
| 11 | 4.393 | 1.84 | 1.652 / 58.6 |  |
| 12 | -4.912 | 0.6 | 1.847 / 23.8 |  |
| 13 | 5.009 | 0.287 | air |  |
| 14 | 5.94 | 0.671 | 1.589 / 61.2 | asphere |
| 15 | -57.668 | 0.224 | air | asphere |
| 16 | infinity | 0.735 | 1.517 / 64.2 | plane plate |
| 17 | infinity | 1.568 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.6638E-03 | -3.6203E-04 | 4.934E-05 | 0 |
| 4 | 0 | 5.1206E-03 | -6.6474E-04 | 0 | 0 |
| 14 | 0 | -1.2209E-02 | 2.5597E-04 | -1.8258E-05 | 1.1118E-05 |
| 15 | 0 | -1.1785E-03 | 4.6837E-04 | 3.3444E-04 | -7.1455E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8325 | mm | 0.00733 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
