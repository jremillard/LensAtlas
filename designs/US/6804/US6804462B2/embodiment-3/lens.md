# Camera viewfinder eyepiece with focusing, 4 elements, 50 mm

- lens: US6804462B2/embodiment-3
- source: US6804462B2
- example: Embodiment 3
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 47.18 to 63.63
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera behind the roof prism, by Olympus. Two positive groups
and a negative one make the focal length much shorter than the long way through the prism, so that
the picture looks large. The middle group moves to suit eyes from +1 to -3 dioptres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent lists the lens from the focusing screen to the eye. It is turned round here, so that
  the light starts at the eye: the order is reversed and all radii have the other sign.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Field: image heights up to 22.2.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d6 | focal length |
|---|---|---|---|---|
| 1 | 1000 | 7.246 | 1 | 47.18 |
| 2 | infinity | 5.943 | 2.303 | 50 |
| 3 | -333.333 | 1 | 7.246 | 63.63 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 23 | air | eye |
| 2 | -16.259 | 1.5 | 1.48749 / 70.23 | element 1 |
| 3 | -166.986 | d3 | air |  |
| 4 | 154.705 | 1.5 | 1.80518 / 25.42 | element 2 |
| 5 | 32.073 | 7.9 | 1.58913 / 61.14 | element 3 |
| 6 | -27.357 | d6 | air |  |
| 7 | 123.366 | 4.6 | 1.51633 / 64.14 | element 4 |
| 8 | -48.639 | 6.95 | air |  |
| 9 | infinity | 86 | 1.51633 / 64.14 | prism of the camera, unfolded |
| 10 | infinity | 3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 47.18 | mm | 0.18872 | printed | numerical data 3 |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | numerical data 3 |
| f_3 | focal length | position 3 | 63.63 | mm | 0.25452 | printed | numerical data 3 |
| bf_1 | distance from the last surface to the image | position 1 | 3 | mm | 0.2 | printed | numerical data 3, d_1 |
| bf_2 | distance from the last surface to the image | position 2 | 3 | mm | 0.2 | printed | numerical data 3, d_1 |
| bf_3 | distance from the last surface to the image | position 3 | 3 | mm | 0.2 | printed | numerical data 3, d_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three positions are the printed eye settings of +1, 0, -3 dioptres. The object distance is
  1000 / dioptres. At all three the light meets on the focusing screen within 0.15 mm.
- Stop: the pupil of the eye, at the printed distance of 23 mm behind the last lens.
- Field: Y = 22.2 mm is the printed half diagonal of the picture on the focusing screen.
- The third setting is printed as "+1 ~ 0 ~ -3" in the first line and as 3 in the line of the
  spaces. It is -3.
- The table was read by an AI from the text of the patent and traced before it was taken.
