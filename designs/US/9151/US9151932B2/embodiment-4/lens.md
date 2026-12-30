# Mirror telephoto lens, 292.5 mm, f/4

- lens: US9151932B2/embodiment-4
- source: US9151932B2
- example: Embodiment 4 (tables 7 and 8) in text.md
- type: camera lens, mirrors and lenses
- elements: 10
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 292.549
- f_number: 4.0
- half_field_deg: 2.8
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
- Obscuration: radius 18 at the front lens and 14 at the main mirror, as printed.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d13 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 292.549 | infinity | 4 | 2.8 | 0.945 | 18.438041 | 49.944011 | 1.023017 |
| 2 | 236.93 | 2831.156394 | 4.78 | 2.28 | 14.011863 | 5.371177 | 49.944011 | 1.011356 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 236.336 | 6.75 | 1.5168 / 64.2 | lens at the front; the small mirror sits in its middle, semi-diameter 37.5 |
| 2 | sphere | infinity | 51 | air | semi-diameter 37.27 |
| 3 | sphere | -146.726 | 6 | 1.5168 / 64.2 | main mirror, silvered on its back, semi-diameter 33.13 |
| 4 | sphere | -214.196 | -6 | mirror | main mirror, silvered on its back, semi-diameter 33.3 |
| 5 | sphere | -146.726 | -48.75 | air | main mirror, silvered on its back, semi-diameter 31.28 |
| 6 | sphere | -54.304 | -3.75 | 1.497 / 81.61 | small mirror group, light passes twice, semi-diameter 15.1 |
| 7 | sphere | -290.668 | -0.525 | air | small mirror group, light passes twice, semi-diameter 14.48 |
| 8 | sphere | 839.663 | -3 | 1.7725 / 49.62 | small mirror group, light passes twice, semi-diameter 14.45 |
| 9 | sphere | -158.25 | 3 | mirror | small mirror group, light passes twice, semi-diameter 13.56 |
| 10 | sphere | 839.663 | 0.525 | air | small mirror group, light passes twice, semi-diameter 13.31 |
| 11 | sphere | -290.668 | 3.75 | 1.497 / 81.61 | small mirror group, light passes twice, semi-diameter 13.3 |
| 12 | sphere | -54.304 | 19.875 | air | small mirror group, light passes twice, semi-diameter 13.17 |
| 13 | sphere | infinity | d13 | air | stop, semi-diameter 8.65 |
| 14 | sphere | -533.073 | 3 | 1.834 / 37.34 | focusing group, semi-diameter 8.5 |
| 15 | sphere | -44.008 | 1.13 | 1.618 / 63.39 | focusing group, semi-diameter 8.5 |
| 16 | sphere | 27.188 | d16 | air | focusing group, semi-diameter 8 |
| 17 | sphere | 34.011 | 3 | 1.48749 / 70.44 | semi-diameter 8.5 |
| 18 | sphere | 116.817 | d18 | air | semi-diameter 8.5 |
| 19 | sphere | infinity | 2 | 1.5168 / 64.2 | filter, semi-diameter 14 |
| 20 | sphere | infinity | d20 | air | filter, semi-diameter 14.15 |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.549 | mm | 0.05 | printed | Embodiment 4 (tables 7 and 8) in text.md |
| image_1 | paraxial image from the last surface | position 1 | 1.023017 | mm | 0.06 | printed | Embodiment 4 (tables 7 and 8) in text.md |
| image_2 | paraxial image from the last surface | position 2 | 1.011356 | mm | 0.06 | printed | Embodiment 4 (tables 7 and 8) in text.md |
| m_2 | magnification | position 2, printed without sign | 0.105 |  | 0.0003 | printed | Embodiment 4 (tables 7 and 8) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the front lens, is reflected at the silvered back of the main mirror (surface 4),
  passes the lenses of the small mirror group, is reflected at the back of the last of them (surface
  9), passes them again and reaches the camera through the hole of the main mirror.
- The patent also gives focal lengths of the parts: main mirror 134.815, small mirror group
  -124.081, all parts in front of the stop 177.364. Calculated: 134.82, -124.08, 177.36.
- Two numbers are corrected. The thickness of surface 10 is printed as -0.525, which would be a
  negative space; surface 7 shows that it is +0.525. The thickness of surface 5 is printed as
  -53.25. It is -48.75: then the printed focal length 292.549 (calculated 292.548), the focal length
  of the parts in front of the stop 177.364 (177.363), the image distance and the near magnification
  all follow. In the other examples this space is also the space of surface 2 reduced by the same
  share.
- The table was read by an AI from the text of the patent and traced before it was taken.
