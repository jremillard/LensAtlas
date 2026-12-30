# Camera lens, 3 elements, 1 mm, f/2

- lens: US5400072A/table-7
- source: US5400072A
- example: Tables 7 and 8 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a tiny video camera by Hitachi, from the patent "Video camera unit having an airtight
mounting arrangement for an image sensor chip". It has three plastic lenses, two of them with one
aspheric face.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.067 | 0.372 | 1.492 / 56 | element 1 |
| 2 | -2.572 | 0.211 | air |  |
| 3 | -0.372 | 0.267 | 1.492 / 56 | element 2, asphere |
| 4 | -0.368 | 0.295 | air |  |
| 5 | 0.473 | 0.211 | 1.492 / 56 | element 3, asphere |
| 6 | 0.55 | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.9195E+00 | -1.3653E+01 | 1.158E+02 | -3.4051E+03 |
| 5 | 0 | -1.8161E+00 | -2.8735E+01 | 5.6234E+02 | -3.0737E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.014 | printed | Tables 7 and 8 in text.md |
| bf | paraxial focus from the last surface |  | 0.42 | mm | 0.006 | printed | Tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text does not say where the stop is. At surface 3 the light over the field is the sharpest, so
  it is used for drawings.
- The aspheric terms of table 8 are not scaled to the focal length of 1 like the radii. They belong
  to the real lens of about 8.07 mm focal length and are converted here: A4 times 8.07^3 and so on,
  with the opposite sign (the numbers were copied unchanged before). The Seidel table of the patent
  (column SA) proves it: each surface gives the same factor within its printed digits, and the light
  then comes to a much sharper point. On the axis the light spot becomes seven times smaller.
- The table is scaled to a focal length of 1. The printed focal length "1.0" has two digits, the
  table gives 1.013. Radii with three digits explain about half of the difference.
- The Petzval column of table 9 agrees with all radii.
- The table was read by an AI from the text of the patent and traced before it was taken.
