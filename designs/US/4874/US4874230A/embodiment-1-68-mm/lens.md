# Zoom lens, 7 elements, 68 mm, f/5.91

- lens: US4874230A/embodiment-1-68-mm
- source: US4874230A
- example: Embodiment 1, zoom position 68 mm in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68
- f_number: 5.91
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens with a variable power lens
element". It has 7 elements and 1 aspheric surface. The focal length is 68 mm at f/5.91, with a half
field of 17.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.356 | 2.29 | 1.7725 / 49.6 | element 1 |
| 2 | 31.466 | 1.1 | air |  |
| 3 | -27.378 | 1 | 1.80518 / 25.4 | element 2 |
| 4 | -91.855 | 0.91 | air |  |
| 5 | 14.317 | 0.95 | 1.76182 / 26.6 | element 3 |
| 6 | 10.478 | 1.24 | air |  |
| 7 | 111.49 | 1.67 | 1.54072 / 47.2 | element 4 |
| 8 | -21.43 | 1 | air |  |
| 9 | infinity | 1.02 | air | stop |
| 10 | 796.648 | 2.67 | 1.4059 / 52.5 | element 5 |
| 11 | -12.102 | 0.75 | air |  |
| 12 | -9.743 | 3.01 | 1.5927 / 35.3 | element 6 |
| 13 | -10.067 | 3.06 | air |  |
| 14 | -11.5085 | 1.3 | 1.60311 / 60.7 | element 7, asphere |
| 15 | -1912.072 | 33.64185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -1.2891E-02 | 2.39566E-04 | -1.12052E-04 | 4.52586E-06 | 1.62802E-06 | -1.38921E-07 | -2.28338E-09 | -5.74513E-10 | 8.03253E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68 | mm | 0.272 | printed | Embodiment 1, zoom position 68 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 10 belongs to a lens of soft material whose surface is pressed into another curvature.
  That is how this lens zooms, so each zoom position is a lens of its own here.
- The patent gives R of surface 14 and a term with the second power of the distance (A). Both
  together make the curvature on the axis.
- The equation of the asphere is only a picture in the text. A to E are taken as the terms of order
  2, 4, 6, 8 and 10 and A' to D' as those of order 3, 5, 7 and 9, as Canon uses these letters. A of
  order 2 is proved by the three printed focal lengths.
- A flare diaphragm behind the last surface is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
