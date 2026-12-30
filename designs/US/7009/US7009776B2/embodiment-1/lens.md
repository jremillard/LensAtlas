# Zoom projection lens for a display below the axis, 36.8 to 43.8 mm, with lenses shifted on purpose

- lens: US7009776B2/embodiment-1
- source: US7009776B2
- example: numerical embodiment 1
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

- Object at a distance of 2663.8 from surface 1, the screen.
- Stop: not given. Use the cones at the display, see the notes.
- Aperture: see the table.
- Field: image heights up to 16.7. Points of the display as (x, y): (0, 0), (9.27, 0), (0, -6.95), (9.27, -6.95), (0, -13.9), (9.27, -13.9).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 35, plane.

| position | d6 | d14 | d17 | d24 | F-number |
|---|---|---|---|---|---|
| 1 | 11.4 | 14.55 | 1.26 | 0.5 | 2.0 |
| 2 | 3.28 | 14.76 | 2.82 | 6.84 | 2.21 |

Position 1 is the wide end, 2 the telephoto end. The object is the screen, 2.8 m from the display.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 80.896 | 1.9 | 1.528 / 63.8 | surface 1 in the patent |
| 2 | sphere | 27.035 | 7.55 | air | surface 2 in the patent |
| 3 | sphere | -152.144 | 1.7 | 1.487 / 70.2 | surface 3 in the patent |
| 4 | sphere | 53.142 | 3.17 | air | surface 4 in the patent |
| 5 | sphere | 44.02 | 2.74 | 1.806 / 40.9 | surface 5 in the patent |
| 6 | sphere | 73.404 | d6 | air | surface 6 in the patent |
| 7 | sphere | 77.614 | 4.57 | 1.772 / 49.6 | surface 7 in the patent |
| 8 | sphere | -104.947 | 0.15 | air | surface 8 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 49.995 | 4.49 | 1.822 / 39 | surface 9 in the patent |
| 11 | sphere | -291.846 | 0.46 | air | surface 10 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -157.045 | 1.22 | 1.847 / 23.8 | surface 11 in the patent |
| 14 | sphere | 113.077 | d14 | air | surface 12 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | 50.846 | 2.64 | 1.712 / 52.3 | surface 13 in the patent |
| 17 | sphere | -117.71 | d17 | air | surface 14 in the patent |
| 18 | sphere | 1098.317 | 1 | 1.61 / 36.4 | surface 15 in the patent |
| 19 | sphere | 23.148 | 10.16 | air | surface 16 in the patent |
| 20 | sphere | -16.5 | 1.54 | 1.723 / 29.7 | surface 17 in the patent |
| 21 | sphere | 103.319 | 8.27 | 1.487 / 70.2 | surface 18 in the patent |
| 22 | sphere | -24 | 0.15 | air | surface 19 in the patent |
| 23 | sphere | -674.198 | 5.59 | 1.658 / 50.9 | surface 20 in the patent |
| 24 | sphere | -37.633 | d24 | air | surface 21 in the patent |
| 25 | sphere | 83.582 | 6 | 1.744 / 44.8 | surface 22 in the patent |
| 26 | sphere | -99.844 | 8 | air | surface 23 in the patent |
| 27 | sphere | infinity | 32 | 1.516 / 64.1 | surface 24 in the patent |
| 28 | sphere | infinity | 0 | air | surface 25 in the patent |
| 29 | sphere | infinity | 0.8 | 1.76 / 55 | surface 26 in the patent |
| 30 | sphere | infinity | 0 | air | surface 27 in the patent |
| 31 | sphere | infinity | 0.2 | 1.5 / 65 | surface 28 in the patent |
| 32 | sphere | infinity | 0 | air | surface 29 in the patent |
| 33 | sphere | infinity | 2.3 | 1.49 / 65 | surface 30 in the patent |
| 34 | sphere | infinity | 1.89 | air | surface 31 in the patent |
| 35 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 9 | 0 | -0.01 | 0 | 0 | 0 | decenter first |
| 12 | 0 | -0.03 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 0.04 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length for the light from the screen | position 1 | 36.8 | mm | 0.15 | printed | head of the table |
| f_2 | focal length for the light from the screen | position 2 | 43.8 | mm | 0.15 | printed | head of the table |

## Printed but not compared

- Curves of the aberrations in figures of the patent.
- Field angles 48.7 and 41.6 degrees: they are for the farthest corner of the display.

## Notes

- Aperture: the light at the display is taken as cones with their middle parallel to the axis, as
  usual for three displays and color prisms. The width of a cone is from the F-number. The patent
  does not say where the stop is.
- Field: the display is 18.5 x 13.9 mm (13.9 mm is printed, the width follows from the shape 4:3
  and from the printed field angle). Its middle lies 6.95 mm below the axis.
- The distance from the last glass to the display is not printed. The value here, 1.89 mm, gives
  the sharpest picture on a screen 2.8 m from the display. It is the same for both positions.
- Check: light from six points of the display was traced backwards to the screen. It meets there
  within 1.2 to 3.4 mm (rms diameter) in the wide position and 1.2 to 2.5 mm in the tele position.
  The picture is about 1.4 m wide.
- The surfaces 9, 10, 11, 12 of the patent are shifted on purpose, by very little. This makes the
  picture better on the side of the axis where the display is.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
