# Eyepiece for the display of a hybrid finder, 6 elements

- lens: US9798121B2/example-3-display
- source: US9798121B2
- example: Example 3, display optical system, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 17.45
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for the display of a hybrid finder by Fujifilm from the patent "Finder and imaging
apparatus". It has 6 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: not given in the text. Use 4. No expected value depends on it.
- Half field: see the table.
- Image plane: the display, at the printed distance (the last thickness).

| position | half field (deg) | object distance | d3 | d5 |
|---|---|---|---|---|
| 1 | 17.45 | -1000 | 2.1412 | 1.8751 |
| 2 | 17.45 | 500 | 0.8559 | 3.1604 |
| 3 | 17.45 | -250 | 3.2863 | 0.7301 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 13.15 | air | stop |
| 2 | 34.0388 | 0.7 | 1.68893 / 31.07 |  |
| 3 | 18.1947 | d3 | air |  |
| 4 | 20.3689 | 4.2222 | 1.83481 / 42.72 |  |
| 5 | -29.4408 | d5 | air |  |
| 6 | -37.9841 | 0.7 | 2.001 / 29.13 |  |
| 7 | infinity | 0.1 | air |  |
| 8 | infinity | 7.5 | 1.5168 / 64.20 | plane plate |
| 9 | infinity | 9 | 1.5168 / 64.20 | plane plate |
| 10 | infinity | 0.1 | air |  |
| 11 | 17.9857 | 2.6848 | 1.816 / 46.62 |  |
| 12 | 60.974 | 0.1 | air |  |
| 13 | 15.6548 | 3.6145 | 1.883 / 40.76 |  |
| 14 | -119.6399 | 0.5387 | air |  |
| 15 | -34.1142 | 0.7 | 1.95906 / 17.47 |  |
| 16 | 11.938 | 4.6006 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance of the display from the last surface | position 1, light from the object distance given above | 4.6006 | mm | 0.25 | printed | lens table in text.md |
| image_2 | distance of the display from the last surface | position 2, light from the object distance given above | 4.6006 | mm | 0.25 | printed | lens table in text.md |
| image_3 | distance of the display from the last surface | position 3, light from the object distance given above | 4.6006 | mm | 0.25 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 17 - n of the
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
- The table was read by an AI from the text of the patent and traced before it was taken.
