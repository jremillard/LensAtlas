# Camera lens, 4 elements, 1 mm, f/1.8

- lens: US5400072A/table-4
- source: US5400072A
- example: Tables 4 and 5 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a tiny video camera by Hitachi, from the patent "Video camera unit having an
airtight mounting arrangement for an image sensor chip". It has four plastic lenses, three of them
with one aspheric face.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.373 | 0.244 | 1.492 / 57.8 | element 1 |
| 2 | 0.873 | 0.484 | air | asphere |
| 3 | -2.754 | 0.53 | 1.492 / 57.8 | element 2 |
| 4 | -1.281 | 0.203 | air |  |
| 5 | 0.907 | 0.831 | 1.492 / 57.8 | element 3, asphere |
| 6 | -1.095 | 0.024 | air |  |
| 7 | 1.513 | 0.244 | 1.492 / 57.8 | element 4, asphere |
| 8 | 0.763 | 0.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 8.552E-03 | -1.738E-03 | 3.566E-04 | -1.479E-05 |
| 5 | 0 | -9.626E-04 | 3.333E-04 | 4.444E-05 | 1.403E-06 |
| 7 | 0 | -1E-02 | 5.172E-03 | -5.253E-03 | 5.906E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Tables 4 and 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.89 | mm | 0.006 | printed | Tables 4 and 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1.
- The radii of the surfaces 3, 4 and 6 are printed without a minus sign. The Petzval column of table
  6 proves the signs: its values are inversely proportional to the radii, and with the signs the
  focal length and image distance fit.
- The text does not say where the stop is.
- The table was read by an AI from the text of the patent and traced before it was taken.
