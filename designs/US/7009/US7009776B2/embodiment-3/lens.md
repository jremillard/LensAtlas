# Zoom projection lens for a display below the axis, 36.8 to 43.8 mm, with lenses shifted on purpose

- lens: US7009776B2/embodiment-3
- source: US7009776B2
- example: numerical embodiment 3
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
so that the picture goes upwards. Some lenses are moved off the axis by a very small amount to
make the picture sharper there. The list starts at the screen. By Canon, from the patent
"Projection optical system and projection apparatus using the same".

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

- Object at a distance of 2664.1 from surface 1, the screen.
- Stop: not given. Use the cones at the display, see the notes.
- Aperture: see the table.
- Field: image heights up to 15.5. Points of the display as (x, y): (0, 1.42), (9.27, 1.42), (0, -5.53), (9.27, -5.53), (0, -12.48), (9.27, -12.48).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 36, plane.

| position | d6 | d14 | d16 | d19 | d25 | F-number |
|---|---|---|---|---|---|---|
| 1 | 12.31 | 13.64 | 1.25 | 9.03 | 0.5 | 1.74 |
| 2 | 2.76 | 14.24 | 1.96 | 9.84 | 7.93 | 1.89 |

Position 1 is the wide end, 2 the telephoto end. The object is the screen, 2.8 m from the display.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 105.12 | 1.85 | 1.596 / 59.3 | surface 1 in the patent |
| 2 | sphere | 29.678 | 6.98 | air | surface 2 in the patent |
| 3 | sphere | -116.391 | 1.65 | 1.487 / 70.2 | surface 3 in the patent |
| 4 | sphere | 64.955 | 3.22 | air | surface 4 in the patent |
| 5 | sphere | 55.702 | 3.27 | 1.834 / 37.2 | surface 5 in the patent |
| 6 | sphere | 204.055 | d6 | air | surface 6 in the patent |
| 7 | sphere | 91.452 | 4.26 | 1.772 / 49.6 | surface 7 in the patent |
| 8 | sphere | -98.093 | 0.15 | air | surface 8 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 53.428 | 4.01 | 1.772 / 49.6 | surface 9 in the patent |
| 11 | sphere | -1378.069 | 0.79 | air | surface 10 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -155.089 | 1.5 | 1.847 / 23.8 | surface 11 in the patent |
| 14 | sphere | 251.082 | d14 | air | surface 12 in the patent |
| 15 | sphere | 65.396 | 3.19 | 1.697 / 55.5 | surface 13 in the patent |
| 16 | sphere | -69.039 | d16 | air | surface 14 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -117.255 | 1 | 1.587 / 39.3 | surface 15 in the patent |
| 19 | sphere | 23.897 | d19 | air | surface 16 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | -17.199 | 1.54 | 1.71 / 29.5 | surface 17 in the patent |
| 22 | sphere | 93.433 | 8.69 | 1.487 / 70.2 | surface 18 in the patent |
| 23 | sphere | -24.699 | 0.15 | air | surface 19 in the patent |
| 24 | sphere | -1379.705 | 5.68 | 1.658 / 50.9 | surface 20 in the patent |
| 25 | sphere | -39.314 | d25 | air | surface 21 in the patent |
| 26 | sphere | 73.157 | 6.03 | 1.744 / 44.8 | surface 22 in the patent |
| 27 | sphere | -120.125 | 4.8 | air | surface 23 in the patent |
| 28 | sphere | infinity | 32 | 1.516 / 64.1 | surface 24 in the patent |
| 29 | sphere | infinity | 0 | air | surface 25 in the patent |
| 30 | sphere | infinity | 0.8 | 1.76 / 55 | surface 26 in the patent |
| 31 | sphere | infinity | 0 | air | surface 27 in the patent |
| 32 | sphere | infinity | 0.2 | 1.5 / 65 | surface 28 in the patent |
| 33 | sphere | infinity | 0 | air | surface 29 in the patent |
| 34 | sphere | infinity | 2.3 | 1.49 / 65 | surface 30 in the patent |
| 35 | sphere | infinity | 5.12 | air | surface 31 in the patent |
| 36 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 9 | 0 | -0.21 | 0 | 0 | 0 | decenter first |
| 12 | 0 | 0.21 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -0.16 | 0 | 0 | 0 | decenter first |
| 20 | 0 | 0.16 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length for the light from the screen | position 1 | 36.8 | mm | 0.15 | printed | head of the table |
| f_2 | focal length for the light from the screen | position 2 | 43.8 | mm | 0.15 | printed | head of the table |

## Printed but not compared

- Curves of the aberrations in figures of the patent.
- Field angles 45.8 and 39.1 degrees: they are for the farthest corner of the display.

## Notes

- Aperture: the light at the display is taken as cones with their middle parallel to the axis, as
  usual for three displays and color prisms. The width of a cone is from the F-number. The patent
  does not say where the stop is.
- Field: the display is 18.5 x 13.9 mm (13.9 mm is printed, the width follows from the shape 4:3
  and from the printed field angle). Its middle lies 5.53 mm below the axis.
- The distance from the last glass to the display is not printed. The value here, 5.12 mm, gives
  the sharpest picture on a screen 2.8 m from the display. It is the same for both positions.
- Check: light from six points of the display was traced backwards to the screen. It meets there
  within 0.9 to 4.9 mm (rms diameter) in the wide position and 2.2 to 8.8 mm in the tele position.
  The picture is about 1.4 m wide.
- The surfaces 9, 10, 15, 16 of the patent are shifted on purpose, by very little. This makes the
  picture better on the side of the axis where the display is.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
