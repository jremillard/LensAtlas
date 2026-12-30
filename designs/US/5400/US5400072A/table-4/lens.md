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
- Stop: not given in the text. Use surface 5. No expected value depends on it.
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
| 2 | 0 | 5.8554E-01 | -1.9916E+00 | 6.8389E+00 | -4.7472E+00 |
| 5 | 0 | -6.5907E-02 | 3.8193E-01 | 8.5228E-01 | 4.5032E-01 |
| 7 | 0 | -6.8468E-01 | 5.9266E+00 | -1.0074E+02 | 1.8957E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Tables 4 and 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.89 | mm | 0.006 | printed | Tables 4 and 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text does not say where the stop is. At surface 5 the light over the field is the sharpest, so
  it is used for drawings.
- The aspheric terms of table 5 are not scaled to the focal length of 1 like the radii. They belong
  to the real lens of 4.09 mm focal length and are converted here: A4 times 4.09^3 and so on (the
  numbers were copied unchanged before). The Seidel table of the patent (column SA) proves it: each
  surface gives the same factor within its printed digits, and the light then comes to a much
  sharper point. The factors from surfaces 2, 5 and 7 are 68.4, 68.6 and 68.4.
- The table is scaled to a focal length of 1.
- The radii of the surfaces 3, 4 and 6 are printed without a minus sign. The Petzval column of table
  6 proves the signs: its values are inversely proportional to the radii, and with the signs the
  focal length and image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
