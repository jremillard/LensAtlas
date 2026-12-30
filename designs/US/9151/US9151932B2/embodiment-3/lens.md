# Mirror telephoto lens, 390 mm, f/5.11

- lens: US9151932B2/embodiment-3
- source: US9151932B2
- example: Embodiment 3 (tables 5 and 6) in text.md
- type: camera lens, mirrors and lenses
- elements: 10
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 390.0117
- f_number: 5.108
- half_field_deg: 2.123
- wavelength_um: 0.5876
- reading: AI

## Description

Short telephoto lens with a long focal length for a camera with a sensor of about 28 mm diagonal. By
Samsung Electronics Co., Ltd., from the patent "Reflective type telephoto lens and photographing
apparatus including the same". A main mirror and a small mirror fold the light twice; both are
silvered on the back of glass. Behind the stop a small light group moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The light stays behind a mirror in the material it came from.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Obscuration: radius 17.5 at the front lens and 15 at the main mirror, as printed.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 390.0117 | infinity | 5.108 | 2.123 | 1.26 | 76.4711 | 1.029071 |
| 2 | 318.198 | 4000 | 5.443 | 1.807 | 22.26 | 55.47098 | 1.038376 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 404.821 | 8 | 1.5168 / 64.2 | lens at the front; the small mirror sits in its middle, semi-diameter 45 |
| 2 | sphere | -962.912 | 66.05 | air | semi-diameter 44.75 |
| 3 | sphere | -165.549 | 6 | 1.5168 / 64.2 | main mirror, silvered on its back, semi-diameter 45 |
| 4 | sphere | -255.521 | -6 | mirror | main mirror, silvered on its back, semi-diameter 38.03 |
| 5 | sphere | -165.549 | -63.05 | air | main mirror, silvered on its back, semi-diameter 35.92 |
| 6 | sphere | -75.195 | -4 | 1.6516 / 58.4 | small mirror group, light passes twice, semi-diameter 15.5 |
| 7 | sphere | -189.522 | -1 | air | small mirror group, light passes twice, semi-diameter 14.81 |
| 8 | sphere | -1200 | -2 | 1.72342 / 37.99 | small mirror group, light passes twice, semi-diameter 14.64 |
| 9 | sphere | -180.628 | 2 | mirror | small mirror group, light passes twice, semi-diameter 14.16 |
| 10 | sphere | -1200 | 1 | air | small mirror group, light passes twice, semi-diameter 14.07 |
| 11 | sphere | -189.522 | 4 | 1.6516 / 58.4 | small mirror group, light passes twice, semi-diameter 14.03 |
| 12 | sphere | -75.195 | 28 | air | small mirror group, light passes twice, semi-diameter 13.99 |
| 13 | sphere | infinity | d13 | air | stop, semi-diameter 9.6 |
| 14 | sphere | -238.281 | 3.5 | 1.7995 / 42.34 | moves for focusing, semi-diameter 9.13 |
| 15 | sphere | -30.786 | 1.5 | 1.691 / 54.7 | moves for focusing, semi-diameter 9.17 |
| 16 | sphere | 32.627 | 10.85 | air | moves for focusing, semi-diameter 9.15 |
| 17 | sphere | 42.837 | 4 | 1.51823 / 58.96 | semi-diameter 11.42 |
| 18 | sphere | infinity | d18 | air | semi-diameter 11.5 |
| 19 | sphere | infinity | 2.8 | 1.5168 / 64.2 | filter, semi-diameter 14.38 |
| 20 | sphere | infinity | d20 | air | filter, semi-diameter 14.46 |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390.0117 | mm | 0.05 | printed | Embodiment 3 (tables 5 and 6) in text.md |
| image_1 | paraxial image from the last surface | position 1 | 1.029071 | mm | 0.06 | printed | Embodiment 3 (tables 5 and 6) in text.md |
| image_2 | paraxial image from the last surface | position 2 | 1.038376 | mm | 0.06 | printed | Embodiment 3 (tables 5 and 6) in text.md |
| m_2 | magnification | position 2, printed without sign | 0.09734 |  | 0.0003 | printed | Embodiment 3 (tables 5 and 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the front lens, is reflected at the silvered back of the main mirror (surface 4),
  passes the lenses of the small mirror group, is reflected at the back of the last of them (surface
  9), passes them again and reaches the camera through the hole of the main mirror.
- The patent also gives focal lengths of the parts: main mirror 171.258, small mirror group
  -154.997, all parts in front of the stop 223.926. Calculated: 171.04, -154.88, 223.95.
- The patent prints a focal length of -162.109 for the focusing group. It does not follow from the
  table: the three surfaces behind the stop give -47.4. All other values agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
