# Camera viewfinder eyepiece with focusing, 3 elements, 100 mm

- lens: US4509831A/embodiment-1
- source: US4509831A
- example: Embodiment 1
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 3
- object: finite
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece behind the prism of a single-lens reflex camera, by Olympus. A lens inside moves so
that people without glasses can focus it to their eyes, from about +2 to -3 dioptres. The surfaces
are bent so that no color or sharpness is lost while it moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter 15.2.
- Field: image heights up to 13.08.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d7 |
|---|---|---|---|
| 1 | 448.43 | 19.4974 | 3.738 |
| 2 | -1851.852 | 10.8402 | 4.6725 |
| 3 | -267.38 | 2.1815 | 5.607 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 24.297 | air | eye |
| 2 | 143.1785 | 7.476 | 1.6968 | element 1 |
| 3 | -143.1785 | 0.3738 | air |  |
| 4 | 71.1005 | 4.6725 | 1.6968 | element 2 |
| 5 | 985.6041 | d5 | air |  |
| 6 | infinity | 3.738 | 1.78472 | element 3 |
| 7 | 62.7479 | d7 | air |  |
| 8 | infinity | 104.664 | 1.79952 | prism of the camera, unfolded |
| 9 | infinity | 0.0561 | air |  |

Materials are indexes for the d line. No Abbe numbers are printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100.026 | mm | 0.400104 | printed | data of embodiment 1, f_T |
| bf_1 | distance from the last surface to the image | position 1 | 0.0561 | mm | 0.6 | printed | data of embodiment 1 |
| bf_2 | distance from the last surface to the image | position 2 | 0.0561 | mm | 0.6 | printed | data of embodiment 1 |
| bf_3 | distance from the last surface to the image | position 3 | 0.0561 | mm | 0.6 | printed | data of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the exit pupil, where the eye is, at the printed distance from the first lens.
- The three positions are the printed settings of 2.23, -0.54 and -3.74 dioptres. The object
  distance is 1000 / dioptres: seen from the eye, the picture of the focusing screen lies at this
  distance. The flat side of the screen is the printed image. At all three settings the light then
  meets within 0.49 mm.
- The printed focal length belongs to the middle setting.
- The last lens of the table, a flat field lens (surfaces 10 and 11, index 1.8061, radius -48.9865,
  5.981 thick), lies behind the focusing screen on its flat side and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
