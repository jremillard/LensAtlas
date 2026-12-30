# Zoom projection lens for a display below the axis, 35.7 to 42.5 mm, with lenses tilted on purpose

- lens: US7009776B2/embodiment-2
- source: US7009776B2
- example: numerical embodiment 2
- type: zoom projection lens
- elements: 12
- surfaces: sphere, tilted and decentered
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
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 2666.8 from surface 1, the screen.
- Stop: not given. Use the cones at the display, see the notes.
- Aperture: see the table.
- Field: image heights up to 16.7. Points of the display as (x, y): (0, 0), (9.27, 0), (0, -6.95), (9.27, -6.95), (0, -13.9), (9.27, -13.9).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 38, plane.

| position | d6 | d11 | d13 | d23 | F-number |
|---|---|---|---|---|---|
| 1 | 11.86 | 14.09 | 1.59 | 0.5 | 2.34 |
| 2 | 5.8 | 15.57 | 4.37 | 2.3 | 2.64 |

Position 1 is the wide end, 2 the telephoto end. The object is the screen, 2.8 m from the display.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 99.862 | 3.24 | 1.834 / 37.2 | surface 1 in the patent |
| 2 | sphere | 555.313 | 0.2 | air | surface 2 in the patent |
| 3 | sphere | 76.097 | 1.65 | 1.487 / 70.2 | surface 3 in the patent |
| 4 | sphere | 26.057 | 7.29 | air | surface 4 in the patent |
| 5 | sphere | -64.814 | 1.5 | 1.535 / 60.1 | surface 5 in the patent |
| 6 | sphere | 44.723 | d6 | air | surface 6 in the patent |
| 7 | sphere | 43.733 | 4.92 | 1.834 / 37.2 | surface 7 in the patent |
| 8 | sphere | -136.694 | 3.61 | air | surface 8 in the patent |
| 9 | sphere | 82.896 | 4.81 | 1.673 / 44.4 | surface 9 in the patent |
| 10 | sphere | -34.052 | 1.1 | 1.844 / 25.1 | surface 10 in the patent |
| 11 | sphere | -3601.855 | d11 | air | surface 11 in the patent |
| 12 | sphere | 32.578 | 2.74 | 1.639 / 58.1 | surface 12 in the patent |
| 13 | sphere | -92.204 | d13 | air | surface 13 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -124.064 | 0.85 | 1.548 / 52.1 | surface 14 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | 22.329 | 7.1699999 | air | surface 15 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | -15.775 | 1.54 | 1.724 / 31.1 | surface 16 in the patent |
| 20 | sphere | 76.153 | 8 | 1.487 / 70.2 | surface 17 in the patent |
| 21 | sphere | -21.667 | 0.15 | air | surface 18 in the patent |
| 22 | sphere | -138.316 | 4.28 | 1.658 / 50.9 | surface 19 in the patent |
| 23 | sphere | -37.05 | d23 | air | surface 20 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | 66.146 | 6.3999991 | 1.744 / 44.8 | surface 21 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | -86.275 | 0 | air | surface 22 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 5 | air | plane without tilt, only for the zoom space |
| 30 | sphere | infinity | 32 | 1.516 / 64.1 | surface 23 in the patent |
| 31 | sphere | infinity | 0 | air | surface 24 in the patent |
| 32 | sphere | infinity | 0.8 | 1.52 / 65 | surface 25 in the patent |
| 33 | sphere | infinity | 0 | air | surface 26 in the patent |
| 34 | sphere | infinity | 1.7 | 1.52 / 65 | surface 27 in the patent |
| 35 | sphere | infinity | 0 | air | surface 28 in the patent |
| 36 | sphere | infinity | 0.5 | 1.52 / 65 | surface 29 in the patent |
| 37 | sphere | infinity | 5.71 | air | surface 30 in the patent |
| 38 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 14 | 0 | 0 | 0.01 | 0 | 0 | decenter first |
| 16 | 0 | 0.0001484 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 0.0012514 | -0.01 | 0 | 0 | decenter first |
| 24 | 0 | 0 | 0.03 | 0 | 0 | decenter first |
| 26 | 0 | 0.003351 | 0 | 0 | 0 | decenter first |
| 28 | 0 | 0 | -0.03 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length for the light from the screen | position 1 | 35.7 | mm | 0.15 | printed | head of the table |
| f_2 | focal length for the light from the screen | position 2 | 42.5 | mm | 0.15 | printed | head of the table |

## Printed but not compared

- Curves of the aberrations in figures of the patent.
- Field angles 50 and 42.8 degrees: they are for the farthest corner of the display.

## Notes

- Aperture: the light at the display is taken as cones with their middle parallel to the axis, as
  usual for three displays and color prisms. The width of a cone is from the F-number. The patent
  does not say where the stop is.
- Field: the display is 18.5 x 13.9 mm (13.9 mm is printed, the width follows from the shape 4:3
  and from the printed field angle). Its middle lies 6.95 mm below the axis.
- The distance from the last glass to the display is not printed. The value here, 5.71 mm, gives
  the sharpest picture on a screen 2.8 m from the display. It is the same for both positions.
- Check: light from six points of the display was traced backwards to the screen. It meets there
  within 0.6 to 6.0 mm (rms diameter) in the wide position and 0.5 to 3.1 mm in the tele position.
  The picture is about 1.4 m wide.
- The patent does not say which way a positive tilt turns. The tilts here turn the z axis towards
  -y. The other way changes the picture very little. Each surface is tilted about its own vertex.
- The surfaces 14, 15, 21, 22 of the patent are tilted on purpose, by very little. This makes the
  picture better on the side of the axis where the display is.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
