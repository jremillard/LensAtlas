# Zoom projection lens for a display below the axis, 36.9 to 43.9 mm, with lenses tilted on purpose

- lens: US7009776B2/embodiment-4
- source: US7009776B2
- example: numerical embodiment 4
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere, tilted and decentered
- materials: index and Abbe number
- configurations: 2
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a projector with three liquid crystal displays. The display sits below the axis,
so that the picture goes upwards. Some lenses are tilted by a very small amount to make the
picture sharper there. The list starts at the screen. By Canon, from the patent "Projection
optical system and projection apparatus using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the shift along y and the tilt about x of some surfaces. The shifts and tilts
  between the surfaces here were calculated from them.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 2653.8 from surface 1, the screen.
- Stop: not given. Use the cones at the display, see the notes.
- Aperture: see the table.
- Field: image heights up to 17.9. Points of the display as (x, y): (0, -1.39), (9.27, -1.39), (0, -8.34), (9.27, -8.34), (0, -15.29), (9.27, -15.29).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 39, plane.

| position | d6 | d12 | d14 | d28 | F-number |
|---|---|---|---|---|---|
| 1 | 11.85 | 15.96 | 1.07 | 0.5 | 2.0 |
| 2 | 2.91 | 15.99 | 2.38 | 8.09 | 2.21 |

Position 1 is the wide end, 2 the telephoto end. The object is the screen, 2.8 m from the display.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 83.188 | 2 | 1.563 / 62.2 | surface 1 in the patent |
| 2 | sphere | 28.105 | 8.44 | air | surface 2 in the patent |
| 3 | sphere | -143.242 | 1.85 | 1.487 / 70.2 | surface 3 in the patent |
| 4 | sphere | 58.394 | 4.75 | air | surface 4 in the patent |
| 5 | sphere | 49.284 | 2.85 | 1.834 / 37.2 | surface 5 in the patent |
| 6 | sphere | 84.707 | d6 | air | surface 6 in the patent |
| 7 | sphere | 66.763 | 4.83 | 1.772 / 49.6 | surface 7 in the patent |
| 8 | sphere | -161.832 | 1.42 | air | surface 8 in the patent |
| 9 | even asphere | 95.4198473 | 5.07 | 1.806 / 40.9 | surface 9 in the patent |
| 10 | sphere | -65.502 | 0.08 | air | surface 10 in the patent |
| 11 | sphere | -65.358 | 1.65 | 1.847 / 23.8 | surface 11 in the patent |
| 12 | sphere | -1529.555 | d12 | air | surface 12 in the patent |
| 13 | sphere | 68.655 | 2.66 | 1.765 / 43.8 | surface 13 in the patent |
| 14 | sphere | -85.931 | d14 | air | surface 14 in the patent |
| 15 | sphere | 2470.621 | 1 | 1.646 / 32.9 | surface 15 in the patent |
| 16 | sphere | 24.322 | 10.74 | air | surface 16 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -16.664 | 1.5399947 | 1.724 / 31 | surface 17 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | 106.43 | 9.129891 | 1.497 / 81.5 | surface 18 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | -25.04 | 0.1499982 | air | surface 19 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | -569.795 | 6.5999267 | 1.658 / 50.9 | surface 20 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | -38.09 | 0 | air | surface 21 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity | d28 | air | plane without tilt, only for the zoom space |
| 29 | sphere | 86.032 | 6.88 | 1.744 / 44.8 | surface 22 in the patent |
| 30 | sphere | -111.369 | 8 | air | surface 23 in the patent |
| 31 | sphere | infinity | 32 | 1.516 / 64.1 | surface 24 in the patent |
| 32 | sphere | infinity | 0 | air | surface 25 in the patent |
| 33 | sphere | infinity | 0.8 | 1.76 / 55 | surface 26 in the patent |
| 34 | sphere | infinity | 0 | air | surface 27 in the patent |
| 35 | sphere | infinity | 0.2 | 1.5 / 65 | surface 28 in the patent |
| 36 | sphere | infinity | 0 | air | surface 29 in the patent |
| 37 | sphere | infinity | 2.3 | 1.49 / 65 | surface 30 in the patent |
| 38 | sphere | infinity | 1.89 | air | surface 31 in the patent |
| 39 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -2.375 | -1.103000E-06 | -2.327000E-10 | -3.348000E-13 | -2.344000E-15 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 17 | 0 | 0 | 0.15 | 0 | 0 | decenter first |
| 19 | 0 | 0.0040317 | 0.13 | 0 | 0 | decenter first |
| 21 | 0 | 0.0446174 | 0 | 0 | 0 | decenter first |
| 23 | 0 | 0.000733 | -0.01 | 0 | 0 | decenter first |
| 25 | 0 | 0.0311017 | -0.18 | 0 | 0 | decenter first |
| 27 | 0 | 0 | -0.09 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length for the light from the screen | position 1 | 36.9 | mm | 0.15 | printed | head of the table |
| f_2 | focal length for the light from the screen | position 2 | 43.9 | mm | 0.15 | printed | head of the table |

## Printed but not compared

- Curves of the aberrations in figures of the patent.
- Field angles 51.7 and 44.3 degrees: they are for the farthest corner of the display.

## Notes

- Aperture: the light at the display is taken as cones with their middle parallel to the axis, as
  usual for three displays and color prisms. The width of a cone is from the F-number. The patent
  does not say where the stop is.
- Field: the display is 18.5 x 13.9 mm (13.9 mm is printed, the width follows from the shape 4:3
  and from the printed field angle). Its middle lies 8.34 mm below the axis.
- The distance from the last glass to the display is not printed. The value here, 1.89 mm, gives
  the sharpest picture on a screen 2.8 m from the display. It is the same for both positions.
- Check: light from six points of the display was traced backwards to the screen. It meets there
  within 1.9 to 4.8 mm (rms diameter) in the wide position and 0.6 to 3.1 mm in the tele position.
  The picture is about 1.4 m wide.
- The patent does not say which way a positive tilt turns. The tilts here turn the z axis towards
  -y. The other way changes the picture very little. Each surface is tilted about its own vertex.
- The surfaces 17, 18, 19, 20, 21 of the patent are tilted on purpose, by very little. This makes
  the picture better on the side of the axis where the display is.
- The radius of surface 9 is left blank in the table. It is 1 / 0.01048 from the line of the
  asphere.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
