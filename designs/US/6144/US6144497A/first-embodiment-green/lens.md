# Projector lens F/3 with two crossed color mirrors behind it and a shifted front group

- lens: US6144497A/first-embodiment-green
- source: US6144497A
- example: first embodiment, construction data for green light
- type: projection
- elements: 9
- surfaces: sphere, even asphere, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens for a projector with three liquid crystal panels. Two color mirrors stand at 45
degrees between the lens and the panels and join red, green and blue. This file has the green
light, which passes both mirrors. Each mirror is a layer between two glass plates. One mirror is
tilted about the vertical and the other about the horizontal, so the blur of one plate cancels
that of the other. The front half of the lens is shifted by 0.3 mm in both directions to remove
the rest. By Minolta, from the patent "Projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the shifts and tilts along the axis of the rear half of the lens. The breaks
  here put the axes back after each part.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ + A12 r¹², with c =
  1/radius.
- Field (x, y): a point of the screen, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 10, diameter 35.32.
- Aperture: 35.32 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 348), (0, -348), (538, 0), (538, 348), (538,
  -348).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 65.5166 | 3 | 1.4914 / 57.82 | shifted front group up to surface 8, surface 1 in the patent |
| 2 | even asphere | 29.1061 | 22.29 | air | asphere, surface 2 in the patent |
| 3 | sphere | -641.5027 | 6 | 1.7545 / 51.57 | surface 3 in the patent |
| 4 | sphere | 51.8861 | 31.39 | air | surface 4 in the patent |
| 5 | sphere | -474.1629 | 5.76 | 1.5361 / 45.97 | surface 5 in the patent |
| 6 | sphere | -121.4176 | 43.04 | air | surface 6 in the patent |
| 7 | sphere | -13330.6672 | 6.14 | 1.73139 / 24.36 | surface 7 in the patent |
| 8 | sphere | -194.0576 | 56.06 | air | surface 8 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 11.12 | air | stop |
| 11 | sphere | 61.2715 | 5.26 | 1.55405 / 41.76 | surface 9 in the patent |
| 12 | sphere | 170.6188 | 23.21 | air | surface 10 in the patent |
| 13 | sphere | 239.4011 | 3 | 1.83382 / 21.05 | surface 11 in the patent |
| 14 | sphere | 57.2459 | 4.84 | air | surface 12 in the patent |
| 15 | sphere | 268.514 | 6.67 | 1.50606 / 67.85 | surface 13 in the patent |
| 16 | sphere | -109.1329 | 1 | air | surface 14 in the patent |
| 17 | sphere | 61.1845 | 10.23 | 1.4875 / 70.44 | surface 15 in the patent |
| 18 | sphere | -255.0825 | 22 | air | surface 16 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0.75 | 1.5168 / 64.2 | first plate of color mirror 5, tilted by 45 degrees, surface 17 in the patent |
| 21 | sphere | infinity | 0.75 | 1.5168 / 64.2 | color-splitting layer between two plates, let through here, surface 18 in the patent |
| 22 | sphere | infinity | 30.6733585 | air | surface 19 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity | 0.75 | 1.5168 / 64.2 | first plate of color mirror 4, tilted by 45 degrees, surface 20 in the patent |
| 25 | sphere | infinity | 0.75 | 1.5168 / 64.2 | color-splitting layer between two plates, let through here, surface 21 in the patent |
| 26 | sphere | infinity | 15.1170094 | air | surface 22 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | 116.2791 | 5 | 1.5268 / 64.2 | lens in front of the display, surface 23 in the patent |
| 29 | sphere | infinity | 6.48 | air | surface 24 in the patent |
| 30 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.991774 | 2.179090E-06 | 1.877610E-09 | -1.847950E-12 | 2.269660E-15 | -8.313520E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 9 | -0.3 | -0.3 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 23 | 0 | -32.1733585 | 45 | 45 | 0 | decenter first |
| 27 | -16.6170094 | 0 | 0 | -45 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance from the last lens surface to the sharpest place | middle of the screen, full aperture | 6.48 | mm | 0.07 | printed | construction data, d24 |

## Printed but not compared

- Largest angle of the ray through the middle of the stop to the axis at the color mirrors: the
  text says 6 degrees. Traced for the corner of the picture: 4.6 degrees.
- Spot diagrams in figures of the patent.

## Notes

- The aperture is printed as F/3. The stop diameter was calculated from it: with 35.31 mm the cone
  of light at the display has the sine 1/6. The patent has no diameter.
- The display measures 22 x 34 mm (printed: 11 and 17 mm to each side). The points of the screen
  were calculated from it with the magnification in the middle, 0.03158 from the screen to the
  display.
- The patent does not show in words to which side the front group is shifted. Of the four ways the
  one was taken that gives the sharpest picture, best also at the edges. It is the side to which
  the normals of the two mirrors lean.
- The plates measure 0.75 mm at right angles to their faces, and the axis meets the first face of
  each mirror at the printed distance. If they were 0.75 mm along the axis, the picture would be
  blurred three times more.
- The last glass has the printed index 1.52680 and Abbe number 64.20. The Abbe number belongs to
  BK7 with the index 1.51680, so the index may be a misprint. It was kept.
- For red and blue light the patent prints d22 = 21.80 and d24 = 6.68 instead of 22.00 and 6.48.
- Check: light from each of the listed points that fills the stop meets on the image within 0.014
  to 0.035 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
