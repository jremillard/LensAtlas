# Camera viewfinder eyepiece with focusing, 3 elements, 55.57 mm

- lens: US6804462B2/embodiment-2
- source: US6804462B2
- example: Embodiment 2
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.41 to 71.04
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

| position | object distance | d3 | d5 | focal length |
|---|---|---|---|---|
| 1 | 1000 | 6.717 | 1 | 52.41 |
| 2 | infinity | 5.537 | 2.18 | 55.57 |
| 3 | -333.333 | 1 | 6.717 | 71.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 23 | air | eye |
| 2 | -38.122 | 1.5 | 1.80518 / 25.42 | element 1 |
| 3 | 103.06 | d3 | air |  |
| 4 | -96.77 | 4.79 | 1.60311 / 60.64 | element 2 |
| 5 | -26.069 | d5 | air |  |
| 6 | 48.162 | 4.44 | 1.60311 / 60.64 | element 3 |
| 7 | -92.341 | 14 | air |  |
| 8 | infinity | 82.4 | 1.51633 / 64.14 | prism of the camera, unfolded |
| 9 | infinity | 2.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.41 | mm | 0.20964 | printed | numerical data 2 |
| f_2 | focal length | position 2 | 55.57 | mm | 0.22228 | printed | numerical data 2 |
| f_3 | focal length | position 3 | 71.04 | mm | 0.28416 | printed | numerical data 2 |
| bf_1 | distance from the last surface to the image | position 1 | 2.5 | mm | 0.2 | printed | numerical data 2, d_1 |
| bf_2 | distance from the last surface to the image | position 2 | 2.5 | mm | 0.2 | printed | numerical data 2, d_1 |
| bf_3 | distance from the last surface to the image | position 3 | 2.5 | mm | 0.2 | printed | numerical data 2, d_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three positions are the printed eye settings of +1, 0, -3 dioptres. The object distance is
  1000 / dioptres. At all three the light meets on the focusing screen within 0.02 mm.
- Stop: the pupil of the eye, at the printed distance of 23 mm behind the last lens.
- Field: Y = 22.2 mm is the printed half diagonal of the picture on the focusing screen.
- The index of the negative lens is printed 1.805189. It is taken as 1.80518, the glass of the other
  embodiments with the same Abbe number.
- The table was read by an AI from the text of the patent and traced before it was taken.
