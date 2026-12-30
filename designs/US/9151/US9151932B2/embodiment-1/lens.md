# Mirror telephoto lens, 390 mm, f/5.04

- lens: US9151932B2/embodiment-1
- source: US9151932B2
- example: Embodiment 1 (tables 1 and 2) in text.md
- type: camera lens, mirrors and lenses
- elements: 10
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 389.9752
- f_number: 5.041
- half_field_deg: 2.129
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
- Obscuration: radius 18.5 at the front lens and 15 at the main mirror, as printed.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d13 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 389.9752 | infinity | 5.041 | 2.129 | 1.26 | 21.8791 | 76.35443 | 1.011176 |
| 2 | 322.67 | 3849.97647 | 6.11 | 1.75 | 20.17915 | 2.95994 | 76.35443 | 1.019147 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 337.244 | 9 | 1.5168 / 64.2 | lens at the front; the small mirror sits in its middle, semi-diameter 38.7 |
| 2 | sphere | infinity | 68 | air | semi-diameter 38.42 |
| 3 | sphere | -203.289 | 8 | 1.5168 / 64.2 | main mirror, silvered on its back, semi-diameter 34.52 |
| 4 | sphere | -286.926 | -8 | mirror | main mirror, silvered on its back, semi-diameter 34.69 |
| 5 | sphere | -203.289 | -65 | air | main mirror, silvered on its back, semi-diameter 32.76 |
| 6 | sphere | -91.576 | -5 | 1.56883 / 56.04 | small mirror group, light passes twice, semi-diameter 16.2 |
| 7 | sphere | -183.781 | -0.7 | air | small mirror group, light passes twice, semi-diameter 15.2 |
| 8 | sphere | -934.948 | -4 | 1.7495 / 35.04 | small mirror group, light passes twice, semi-diameter 15.14 |
| 9 | sphere | -227.402 | 4 | mirror | small mirror group, light passes twice, semi-diameter 14.35 |
| 10 | sphere | -934.948 | 0.7 | air | small mirror group, light passes twice, semi-diameter 14.11 |
| 11 | sphere | -183.781 | 5 | 1.56883 / 56.04 | small mirror group, light passes twice, semi-diameter 14.08 |
| 12 | sphere | -91.576 | 26.5 | air | small mirror group, light passes twice, semi-diameter 13.89 |
| 13 | sphere | infinity | d13 | air | stop, semi-diameter 9.6 |
| 14 | sphere | 607.336 | 3.23 | 1.7495 / 35.04 | focusing group, semi-diameter 9.67 |
| 15 | sphere | -39.368 | 1 | 1.697 / 48.51 | focusing group, semi-diameter 9.66 |
| 16 | sphere | 43.456 | d16 | air | focusing group, semi-diameter 9.62 |
| 17 | sphere | 55.943 | 4 | 1.48749 / 70.44 | semi-diameter 11 |
| 18 | sphere | 560.823 | d18 | air | semi-diameter 11 |
| 19 | sphere | infinity | 2.8 | 1.5168 / 64.2 | filter, semi-diameter 14.47 |
| 20 | sphere | infinity | d20 | air | filter, semi-diameter 14.57 |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 389.9752 | mm | 0.05 | printed | Embodiment 1 (tables 1 and 2) in text.md |
| image_1 | paraxial image from the last surface | position 1 | 1.011176 | mm | 0.06 | printed | Embodiment 1 (tables 1 and 2) in text.md |
| image_2 | paraxial image from the last surface | position 2 | 1.019147 | mm | 0.06 | printed | Embodiment 1 (tables 1 and 2) in text.md |
| m_2 | magnification | position 2, printed without sign | 0.10482 |  | 0.0003 | printed | Embodiment 1 (tables 1 and 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the front lens, is reflected at the silvered back of the main mirror (surface 4),
  passes the lenses of the small mirror group, is reflected at the back of the last of them (surface
  9), passes them again and reaches the camera through the hole of the main mirror.
- The patent also gives focal lengths of the parts: main mirror 175.415, small mirror group
  -147.676, all parts in front of the stop 250.518. Calculated: 175.27, -147.75, 250.47.
- The table was read by an AI from the text of the patent and traced before it was taken.
