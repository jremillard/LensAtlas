# Low light lens for near infrared, 20 mm F/1.25

- lens: US5386315A/table-i
- source: US5386315A
- example: Table I, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: several glasses, fused silica, zinc selenide
- configurations: 1
- object: infinity
- focal_length_mm: 20.0
- f_number: 1.25
- half_field_deg: 25
- wavelength_um: 0.8
- reading: AI

## Description

A very fast lens with a wide view for night vision between 700 and 900 nm, by Martin Marietta. Two
lenses of zinc selenide in front of the image tube flatten the picture; one of them has an aspheric
surface cut with a diamond.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, diameter 17.736.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.9493 | 4.064 | 1.453322 | fused silica |
| 2 | 72.8853 | 7.112 | air |  |
| 3 | 35.114992 | 3.999992 | 1.681792 | LaK9 |
| 4 | 17.810988 | 11.928221 | air |  |
| 5 | 31.901384 | 3.944 | 1.764913 | SF56 |
| 6 | 93.5736 | 6.075248 | air |  |
| 7 | infinity | 2.032 | 1.510780 | BK7 plate |
| 8 | infinity | 3.069742 | air |  |
| 9 | infinity | 2.9464 | air | stop |
| 10 | 20.599908 | 7 | 1.681792 | LaK9 |
| 11 | -20.600162 | 2.1375 | 1.764913 | SF56 |
| 12 | 16.462756 | 2.661412 | air |  |
| 13 | 20.600162 | 5.5 | 1.681792 | LaK9 |
| 14 | -34.8361 | 0.127 | air |  |
| 15 | 11.647678 | 3.5625 | 1.681792 | LaK9 |
| 16 | 10.276078 | 2.54 | air |  |
| 17 | 19.70532 | 2.5 | 2.524186 | zinc selenide |
| 18 | 27.673808 | 1 | air | asphere |
| 19 | 35.114992 | 1.75 | 2.524186 | zinc selenide |
| 20 | 17.810988 | 3 | air |  |
| 21 | infinity | 5.6 | 1.453322 | fused silica window of the image tube |
| 22 | infinity | 0 | air |  |

The number is the index at 800 nm. The printed "dispersion factor" belongs to 700 to 900 nm and is
no Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 8.96959 | 1.150413521299E-05 | -1.459950229559E-07 | -5.096886565018E-11 | 4.256615968992E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | Table I, 0.7874 inch |
| back_focus | image distance from the last surface |  | 0 | mm | 0.02 | printed | Table I, 0.0000 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here; the aspheric terms are changed to
  mm.
- Surface n here is surface n + 1 of the patent, which starts with an empty plane. Two empty planes
  at the end are left out.
- Stop: 2 times the printed aperture radius 0.3491 inch.
- The table was read by an AI from the text of the patent and traced before it was taken.
