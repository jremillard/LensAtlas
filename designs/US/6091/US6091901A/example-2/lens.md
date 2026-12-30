# Zoom lens, 8 elements, 26.37 to 124.19 mm, f/4.6 to 13.15

- lens: US6091901A/example-2
- source: US6091901A
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26.37 to 124.19
- f_number: 4.6 to 13.15
- half_field_deg: 33.2 to 7.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
26.37 to 124.19 mm at f/4.6 to 13.15, with a half field of 33.2 to 7.9 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 26.37 | 4.6 | 33.2 | 1.75 | 3 | 12.87 | 6.016845 |
| 2 | 124.19 | 13.15 | 7.9 | 23.95 | 13.38 | 2 | 57.49617 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 390.681 | 1.2 | 1.69858 / 30 | element 1 |
| 2 | 18.17 | 0.64 | air |  |
| 3 | 19.052 | 3.76 | 1.68171 / 56.1 | element 2 |
| 4 | -134.01 | d4 | air |  |
| 5 | -64.714 | 1 | 1.8607 / 42 | element 3 |
| 6 | 20.897 | 1.86 | 1.847 / 23.8 | element 4 |
| 7 | 235.548 | 3.57 | air |  |
| 8 | 15.913 | 2.13 | 1.5595 / 44.1 | element 5 |
| 9 | -205.847 | 0.2 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -17.373 | 1 | 1.847 / 23.8 | element 6, asphere |
| 12 | -100.585 | 1.31 | air |  |
| 13 | 63.491 | 5 | 1.51323 / 67.3 | element 7 |
| 14 | -8.708 | d14 | air | asphere |
| 15 | -11.925 | 1.75 | 1.70062 / 55 | element 8 |
| 16 | 98.355 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 5.4758 | -4.6748E-05 | -1.1883E-06 | 1.3241E-07 | -3.0295E-09 |
| 14 | 0 | 1.0914E-04 | 8.8794E-07 | -8.9055E-09 | 4.5992E-10 |
| 16 | 0 | -9.4592E-05 | 3.2952E-07 | -1.015E-09 | 9.9944E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.37 | mm | 0.105 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 124.19 | mm | 0.497 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints B = 9.4592e-05 for surface 16 without a minus sign. It is read as negative: only
  then does the light come to a focus at both positions, and the other examples have a negative B
  there.
- The table was read by an AI from the text of the patent and traced before it was taken.
