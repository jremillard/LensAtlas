# Objective for a stereo laparoscope, visible and near infrared, 10 elements, 2.3648 mm, f/2.219

- lens: US10359618B2/table-2
- source: US10359618B2
- example: Table 2A, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.3648
- f_number: 2.219
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a stereo laparoscope, visible and near infrared by Nikon from the patent
"Multispectral stereoscopic endoscope system and use of same". It has 10 elements with 4 aspheric
surfaces. The focal length is 2.3648 mm at f/2.219, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 81.942 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.6733 | 0.7945 | 1.755 / 52.30 |  |
| 2 | 2.0905235 | 1.3512 | air | asphere |
| 3 | -13.6475472 | 3.0131 | 1.84666 / 23.78 | asphere |
| 4 | -6.7815 | 0.6555 | 1.456 / 90.90 |  |
| 5 | 4.6671 | 0.6272 | air |  |
| 6 | infinity | 0.2461 | air | stop |
| 7 | 4.1972 | 2.5515 | 1.52855 / 76.98 |  |
| 8 | -2.3834 | 0.6555 | 1.64049 / 60.10 |  |
| 9 | -5.0337 | 0.2411 | air |  |
| 10 | 5.0701 | 2.9682 | 1.456 / 90.90 |  |
| 11 | -3.1133 | 0.6555 | 1.65412 / 39.70 |  |
| 12 | 6.4136092 | 0.2458 | air | asphere |
| 13 | 3.5418 | 3.189 | 1.52855 / 76.98 |  |
| 14 | -4.9165 | 0.6555 | 1.755 / 52.30 |  |
| 15 | -10.7926616 | 0.492 | air | asphere |
| 16 | 3.5446 | 2.1853 | 1.618 / 63.39 |  |
| 17 | 5.1137 | 0.7779 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.02237E-03 | -1.62401E-03 | 4.20459E-05 |
| 3 | 0 | -1.43579E-03 | 2.13614E-04 | 2.3927E-04 |
| 12 | 0 | 3.44743E-05 | -5.35069E-06 | 1.32396E-05 |
| 15 | 0 | 7.32039E-03 | 3.69798E-04 | 4.06906E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3648 | mm | 0.02838 | printed | Table 2A |
| magnification | magnification | object at the printed distance | -0.028 |  | 0.0002 | printed | Table 2A |
| bfl | back focal length | object at infinity | 0.7118 | mm | 0.00285 | printed | Table 2A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no space behind the stop. It is 0.2461 mm here: the printed overall length of
  20.5270 mm minus all other spaces. This lens is the one of Table 1A made 1.642 times larger, and
  0.1498 mm times 1.642 is the same.
- The aspheric surfaces are printed as curvatures; the radius here is 1 divided by the curvature.
- The patent prints the indices at the d line and the wavelength 546.1 nm as reference. The printed
  focal length and distances follow from the d-line indices within the tolerance given.
- Printed for the same lens: entrance pupil diameter 1.0657 mm, 2.6364 mm behind the first surface.
- The patent prints an image height of 1.9826 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
