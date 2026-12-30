# Projection lens with a tilted plate that corrects two color mirrors, f/3.5

- lens: US6231192B1/example-1
- source: US6231192B1
- example: Example 1 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Minolta for a projector with three liquid crystal panels, traced from the screen to the
third panel. The light of this panel passes two tilted color mirrors behind the lens, plates of 2 mm
at 45 degrees, which would blur the picture. A third plate, tilted up and down inside the lens, and
small shifts and tilts of the rear lenses undo this. From the patent "Projecting optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x.
- x is along the long side of the panel, y along the short side.

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 11. An opening of 26 in diameter gives F/3.5 at the panel.
- F-number 3.5 (printed, at the panel).
- Fields, object height in mm as (x, y): (0, 0), (0, 320), (0, -260), (500, 0), (-500, 0), (420,
  250), (-420, -200). The panels are 35 mm x 21 mm.
- Image: surface 23, the panel, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 42.803 | 1.4 | 1.85 / 40.04 | element 1 |
| 2 | sphere | 28.93 | 19.289 | air |  |
| 3 | sphere | 82.277 | 1.4 | 1.85 / 40.04 | element 2 |
| 4 | even asphere | 33.3 | 29.9997 | air | asphere |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 6.326 | 1.5168 / 65.26 | tilted plate, corrects the mirrors, element 3 |
| 7 | sphere | infinity | 17.1528513 | air |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 550.461 | 9.702 | 1.60711 / 34.01 | element 4 |
| 10 | sphere | -103.841 | 80.619 | air |  |
| 11 | sphere | infinity | 9.92994313 | air | stop |
| 12 | coordinate break |  | 0 |  |  |
| 13 | even asphere | 868.469 | 10.962 | 1.49028 / 70.03 | element 5, asphere |
| 14 | sphere | -20.987 | 6.59 | 1.84015 / 23.66 | element 6 |
| 15 | even asphere | -31.465 | 35.0003224 | air | asphere |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 2 | 1.5168 / 65.26 | color mirror M1, light goes through, element 7 |
| 18 | sphere | infinity | 26.2839072 | air |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 2 | 1.5168 / 65.26 | color mirror M2, light goes through, element 8 |
| 21 | sphere | infinity | 19.988672 | air |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -7.00338 | 1.76779E-05 | -3.01695E-08 | 3.15837E-11 | -1.7997E-14 | 0 |
| 13 | 0 | -5.109E-06 | 8.09378E-09 | -7.99855E-11 | 2.49787E-13 | -3.85309E-16 |
| 15 | 0 | -1.17624E-06 | 3.06988E-09 | -2.18337E-11 | 4.68098E-14 | -4.82617E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 8 | -0.0034 | -19.24355 | 45.5329 | -0.0109 | 0 | decenter first |
| 12 | 0.0088718 | -0.4953249 | 0.1111 | -0.0085 | -2.11e-05 | decenter first |
| 16 | -6.1e-06 | 2.14e-05 | 0 | -45 | 0 | decenter first |
| 19 | 28.283969 | 1.2e-05 | 0 | 90.0004 | 0 | decenter first |
| 22 | -21.989079 | 1e-05 | -1.0433449 | -44.987251 | -0.7374912 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the panel to the plane where the light of one screen point is most concentrated | (0, 0), full aperture | 0 | mm | 0.1 | printed | Table 4 in text.md, place of the panel S17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the place of each block as X, Y, Z and two angles, from the vertex of surface 1.
  The shifts, tilts and distances here were calculated from these numbers. A rotation about X of the
  patent turns the axis towards +y, one about Y towards -x: the plates and lenses then stand in
  line, and only so the picture is sharp.
- Check: cones of rays from 7 points of the screen that fill the stop meet on the panel within 11 um
  (rms in x and in y). The screen point 500 mm to the side lands 15.2 mm from the middle of the
  panel, a magnification of 0.0305.
- The epsilon of the patent is 1 + K.
- The patent prints two more examples. The text prints the table of the tilts of Example 1 three
  times and leaves out those of the Examples 2 and 3 (Tables 5 and 6), so they need the page image.
- The table was read by an AI from the text of the patent and traced before it was taken.
