# Mirror telephoto lens, 390.1 mm, f/5.09

- lens: US9151932B2/embodiment-2
- source: US9151932B2
- example: Embodiment 2 (tables 3 and 4) in text.md
- type: camera lens, mirrors and lenses
- elements: 10
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 390.0952
- f_number: 5.091
- half_field_deg: 2.121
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
| 1 | 390.0952 | infinity | 5.091 | 2.121 | 1.26 | 76.06633 | 1.065888 |
| 2 | 318.231 | 4000 | 5.426 | 1.812 | 19.26 | 58.06632 | 1.089076 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 286.758 | 10 | 1.5168 / 64.2 | lens at the front; the small mirror sits in its middle, semi-diameter 45.01 |
| 2 | sphere | infinity | 54.24 | air | semi-diameter 44.5 |
| 3 | sphere | -155.243 | 6 | 1.5168 / 64.2 | main mirror, silvered on its back, semi-diameter 38.81 |
| 4 | sphere | -219.126 | -6 | mirror | main mirror, silvered on its back, semi-diameter 38.93 |
| 5 | sphere | -155.243 | -51.24 | air | main mirror, silvered on its back, semi-diameter 36.48 |
| 6 | sphere | -65.796 | -5 | 1.62041 / 60.34 | small mirror group, light passes twice, semi-diameter 16 |
| 7 | sphere | -128.185 | -0.7 | air | small mirror group, light passes twice, semi-diameter 14.88 |
| 8 | sphere | -426.539 | -2 | 1.7995 / 42.34 | small mirror group, light passes twice, semi-diameter 14.84 |
| 9 | sphere | -148.398 | 2 | mirror | small mirror group, light passes twice, semi-diameter 14.28 |
| 10 | sphere | -426.539 | 0.7 | air | small mirror group, light passes twice, semi-diameter 14.2 |
| 11 | sphere | -128.185 | 5 | 1.62041 / 60.34 | small mirror group, light passes twice, semi-diameter 14.19 |
| 12 | sphere | -65.796 | 26.5 | air | small mirror group, light passes twice, semi-diameter 14.14 |
| 13 | sphere | infinity | d13 | air | stop, semi-diameter 9.68 |
| 14 | sphere | -199.365 | 3.23 | 1.7995 / 42.34 | moves for focusing, semi-diameter 9.28 |
| 15 | sphere | -29.506 | 1 | 1.691 / 54.7 | moves for focusing, semi-diameter 9.3 |
| 16 | sphere | 33.557 | 12.53 | air | moves for focusing, semi-diameter 9.26 |
| 17 | sphere | 46.374 | 4 | 1.51823 / 58.96 | semi-diameter 11.64 |
| 18 | sphere | infinity | d18 | air | semi-diameter 11.72 |
| 19 | sphere | infinity | 3.7 | 1.5168 / 64.2 | filter, semi-diameter 14.37 |
| 20 | sphere | infinity | d20 | air | filter, semi-diameter 14.47 |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390.0952 | mm | 0.05 | printed | Embodiment 2 (tables 3 and 4) in text.md |
| image_1 | paraxial image from the last surface | position 1 | 1.065888 | mm | 0.06 | printed | Embodiment 2 (tables 3 and 4) in text.md |
| image_2 | paraxial image from the last surface | position 2 | 1.089076 | mm | 0.06 | printed | Embodiment 2 (tables 3 and 4) in text.md |
| m_2 | magnification | position 2, printed without sign | 0.09861 |  | 0.0003 | printed | Embodiment 2 (tables 3 and 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the front lens, is reflected at the silvered back of the main mirror (surface 4),
  passes the lenses of the small mirror group, is reflected at the back of the last of them (surface
  9), passes them again and reaches the camera through the hole of the main mirror.
- The patent also gives focal lengths of the parts: main mirror 134.066, small mirror group -102.1,
  all parts in front of the stop 212.721. Calculated: 133.95, -102.07, 212.77.
- The patent prints a focal length of -146.169 for the focusing group. It does not follow from the
  table: the three surfaces behind the stop give -47.4. All other values agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
