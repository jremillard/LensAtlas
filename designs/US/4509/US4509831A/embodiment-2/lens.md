# Camera viewfinder eyepiece with focusing, 2 elements, 100 mm

- lens: US4509831A/embodiment-2
- source: US4509831A
- example: Embodiment 2
- type: eyepiece
- elements: 3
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
- Entrance pupil diameter 7.
- Field: image heights up to 15.8.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d5 |
|---|---|---|---|
| 1 | 400 | 25.356 | 2.673 |
| 2 | -1851.852 | 14.843 | 4.673 |
| 3 | -400 | 8.96 | 6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 24.3 | air | eye |
| 2 | 61.238 | 6.667 | 1.5891 | element 1 |
| 3 | -66.516 | d3 | air |  |
| 4 | -40.9661 | 3.333 | 1.78472 | element 2 |
| 5 | -104.693 | d5 | air |  |
| 6 | infinity | 104.664 | 1.7995 | prism of the camera, unfolded |
| 7 | infinity | 0.184 | air |  |

Materials are indexes for the d line. No Abbe numbers are printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100.02 | mm | 0.40008 | printed | data of embodiment 2, f_T |
| bf_1 | distance from the last surface to the image | position 1 | 0.184 | mm | 0.6 | printed | data of embodiment 2 |
| bf_2 | distance from the last surface to the image | position 2 | 0.184 | mm | 0.6 | printed | data of embodiment 2 |
| bf_3 | distance from the last surface to the image | position 3 | 0.184 | mm | 0.6 | printed | data of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the exit pupil, where the eye is, at the printed distance from the first lens.
- The three positions are the printed settings of 2.5, -0.54 and -2.5 dioptres. The object distance
  is 1000 / dioptres: seen from the eye, the picture of the focusing screen lies at this distance.
  The flat side of the screen is the printed image. At all three settings the light then meets
  within 0.08 mm.
- The printed focal length belongs to the middle setting.
- The radius of surface 3 is printed 66.516 in the description and -66.516 in the claim. The claim
  is right: the printed focal length of this lens, 55.19 mm, follows from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
