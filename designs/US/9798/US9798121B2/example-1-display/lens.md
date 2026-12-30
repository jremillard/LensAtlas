# Eyepiece for the display of a hybrid finder, 6 elements

- lens: US9798121B2/example-1-display
- source: US9798121B2
- example: Example 1, display optical system, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for the display of a hybrid finder by Fujifilm from the patent "Finder and imaging
apparatus". It has 6 elements with 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Half field: see the table.
- Image plane: the display, at the printed distance (the last thickness).

| position | half field (deg) | object distance | d3 | d5 |
|---|---|---|---|---|
| 1 | 15.6 | -1000 | 1.4779 | 1.3313 |
| 2 | 15.6 | 500 | 0.6275 | 2.1817 |
| 3 | 15.6 | -250 | 2.2775 | 0.5317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 13.8413 | air | stop |
| 2 | -18.7611 | 1 | 1.684 / 31.30 | asphere |
| 3 | -40.6872 | d3 | air | asphere |
| 4 | 48.7245 | 3.38 | 1.883 / 40.76 |  |
| 5 | -14.6078 | d5 | air |  |
| 6 | -17.1164 | 0.8 | 1.90366 / 31.31 |  |
| 7 | -30.2836 | 0.1 | air |  |
| 8 | infinity | 5.7 | 1.8515 / 40.78 | plane plate |
| 9 | infinity | 7.2 | 1.8515 / 40.78 | plane plate |
| 10 | infinity | 0.1 | air |  |
| 11 | 9.5542 | 2.95 | 1.7725 / 49.60 |  |
| 12 | 15.8632 | 1.2056 | air |  |
| 13 | infinity | 0.9 | 1.89286 / 20.36 |  |
| 14 | 9.1948 | 2.8918 | air |  |
| 15 | 18.5174 | 2.68 | 1.68893 / 31.07 |  |
| 16 | infinity | 2.4 | air |  |
| 17 | infinity | 3.415 | 1.49023 / 57.49 | plane plate |
| 18 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.2015365 | -8.7628554E-05 | -4.2717282E-07 | 5.5860605E-08 | -6.1771113E-10 | -2.8037465E-10 | -1.12146E-12 | 3.376248E-13 | -2.0922875E-15 |
| 3 | -0.13631861 | 5.369659E-07 | 4.2140008E-07 | -1.9049099E-08 | -5.2874523E-10 | -1.8003018E-11 | -2.4642133E-13 | 1.1639331E-14 | 6.0123325E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the display from the last surface | position 1, light from the object distance given above | 0 | mm | 0.25 | printed | lens table in text.md |
| image_2 | distance of the display from the last surface | position 2, light from the object distance given above | 0 | mm | 0.25 | printed | lens table in text.md |
| image_3 | distance of the display from the last surface | position 3, light from the object distance given above | 0 | mm | 0.25 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 19 - n of the
  patent counted from the display.
- Set for an eye that looks at a picture at -1, +2, -4 dioptres, so the light from the eye runs
  together (negative numbers) or apart (positive ones) at that distance: a negative object distance
  is a point on the side of the lens.
- The stop is the pupil of the eye.
- The positions are the settings for the sight of the user.
- The table has no values for the two variable spaces. These lenses are the same as in the finder of
  this example, so its values are used.
- With the printed spaces the display lies 0.13 to 0.23 mm nearer than the exact focus, about a
  quarter to half a dioptre.
- The first surface of the table is the display itself, behind a plate of 3.415 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
