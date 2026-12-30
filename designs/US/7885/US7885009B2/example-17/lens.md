# Projection lens, 6 elements, 6.5 mm, f/3

- lens: US7885009B2/example-17
- source: US7885009B2
- example: Table 17 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.5
- f_number: 3
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 6 elements and 4 aspheric surfaces. The focal length is 6.5 mm at f/3, with a half field of 35.9
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 712 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.062 | 1 | 1.5891 / 61.1 | element 1 |
| 2 | 5.362 | 1.417 | air |  |
| 3 | -10.686 | 1.147 | 1.8061 / 40.9 | element 2, asphere |
| 4 | 45.051 | 2.926 | air | asphere |
| 5 | 11.61 | 3.247 | 1.6477 / 33.8 | element 3 |
| 6 | -9.299 | 0.854 | air |  |
| 7 | infinity | 1.1 | air | stop |
| 8 | infinity | 4.198 | air |  |
| 9 | -118.837 | 1.002 | 1.8467 / 23.8 | element 4 |
| 10 | 7.361 | 4.951 | 1.497 / 81.5 | element 5 |
| 11 | -8.903 | 1.771 | air |  |
| 12 | 50.613 | 3.457 | 1.7432 / 49.3 | element 6, asphere |
| 13 | -15.145 | 2.499 | air | asphere |
| 14 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 15 | infinity | 2.1 | 1.5168 / 64.2 | glass block or cover glass |
| 16 | infinity | -0.003267866 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 9.555E-03 | 1.9658E-04 | 1.42E-03 | -8.2732E-05 | -1.0599E-06 | -4.2375E-05 | -4.0825E-06 | 4.5691E-06 | 3.3941E-07 | -1.1158E-07 | -7.4452E-08 | 1.4226E-08 | 1.563E-11 | -3.6142E-32 | -1.5165E-24 | 6.3674E-27 | -3.9099E-28 | -3.9099E-30 |
| 4 | -1 | 1.1073E-02 | -6.1848E-03 | 6.9221E-03 | -1.269E-03 | -4.4392E-04 | 1.9501E-04 | 9.985E-06 | -1.2028E-05 | -3.5231E-06 | 2.0149E-06 | -2.3425E-07 | 9.3573E-09 | 1.3191E-10 | -1.4126E-23 | 6.3697E-25 | -4.446E-26 | -3.9099E-28 | -3.9099E-30 |
| 12 | -1 | 3.6383E-04 | -1.1092E-03 | 1.5984E-04 | -1.0931E-05 | 4.0357E-07 | -9.5456E-07 | 2.9388E-07 | -5.5147E-09 | -7.4846E-10 | -2.6624E-09 | 3.202E-11 | 5.879E-11 | 6.7488E-12 | -1.2403E-12 | 4.8921E-33 | 1.3561E-36 | -2.9587E-40 | 5.9245E-30 |
| 13 | -1 | -1.9563E-04 | -2.6369E-04 | -1.0179E-04 | 6.8166E-06 | 3.0449E-06 | 4.1543E-07 | -8.2617E-08 | -1.8699E-08 | -2.3562E-09 | 2.3755E-10 | 9.71E-11 | 5.4163E-12 | -1.755E-12 | -7.1336E-15 | 3.8715E-15 | 1.0866E-36 | -2.0163E-39 | -3.4922E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.5 | mm | 0.039 | printed | Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 7 and 8, and does not say which one is the stop. Used is
  surface 7, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
