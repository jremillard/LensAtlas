# Camera viewfinder eyepiece with focusing, 4 elements, 50.8 mm

- lens: US6804462B2/embodiment-5
- source: US6804462B2
- example: Embodiment 5
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 47.84 to 57.76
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
- Field: image heights up to 21.9.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d6 | focal length |
|---|---|---|---|---|
| 1 | 1000 | 3.44 | 1 | 47.84 |
| 2 | -2000 | 2.88 | 1.56 | 50.8 |
| 3 | -333.333 | 1.75 | 2.69 | 57.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 23 | air | eye |
| 2 | -14.528 | 1 | 1.80610 / 40.92 | element 1 |
| 3 | 24.798 | 2.57 | 1.69680 / 55.53 | element 2 |
| 4 | -118.048 | d4 | air |  |
| 5 | -37.375 | 3.13 | 1.69680 / 55.53 | element 3 |
| 6 | -16.252 | d6 | air |  |
| 7 | 73.436 | 6.89 | 1.48749 / 70.23 | element 4 |
| 8 | -27.127 | 16.14 | air |  |
| 9 | infinity | 80.38 | 1.51633 / 64.14 | prism of the camera, unfolded |
| 10 | infinity | 4.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 47.84 | mm | 0.19136 | printed | numerical data 5 |
| f_2 | focal length | position 2 | 50.8 | mm | 0.2032 | printed | numerical data 5 |
| f_3 | focal length | position 3 | 57.76 | mm | 0.23104 | printed | numerical data 5 |
| bf_1 | distance from the last surface to the image | position 1 | 4.5 | mm | 0.2 | printed | numerical data 5, d_1 |
| bf_2 | distance from the last surface to the image | position 2 | 4.5 | mm | 0.2 | printed | numerical data 5, d_1 |
| bf_3 | distance from the last surface to the image | position 3 | 4.5 | mm | 0.2 | printed | numerical data 5, d_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three positions are the printed eye settings of +1, -0.5, -3 dioptres. The object distance is
  1000 / dioptres. At all three the light meets on the focusing screen within 0.03 mm.
- Stop: the pupil of the eye, at the printed distance of 23 mm behind the last lens.
- Field: Y = 21.9 mm is the printed half diagonal of the picture on the focusing screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
