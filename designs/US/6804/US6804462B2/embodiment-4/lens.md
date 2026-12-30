# Camera viewfinder eyepiece with focusing, 3 elements, 50.02 mm

- lens: US6804462B2/embodiment-4
- source: US6804462B2
- example: Embodiment 4
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 47.05 to 56.99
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

| position | object distance | d3 | d5 | focal length |
|---|---|---|---|---|
| 1 | 1000 | 3.46 | 1.07 | 47.05 |
| 2 | -2000 | 2.92 | 1.61 | 50.02 |
| 3 | -333.333 | 1.83 | 2.7 | 56.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 23 | air | eye |
| 2 | -15.26 | 1.5 | 1.80518 / 25.42 | element 1 |
| 3 | 448.012 | d3 | air |  |
| 4 | -47.972 | 4.2 | 1.60311 / 60.64 | element 2 |
| 5 | -15.951 | d5 | air |  |
| 6 | 60.534 | 6.45 | 1.60311 / 60.64 | element 3 |
| 7 | -36.997 | 13.63 | air |  |
| 8 | infinity | 80.38 | 1.51633 / 64.14 | prism of the camera, unfolded |
| 9 | infinity | 3.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 47.05 | mm | 0.1882 | printed | numerical data 4 |
| f_2 | focal length | position 2 | 50.02 | mm | 0.20008 | printed | numerical data 4 |
| f_3 | focal length | position 3 | 56.99 | mm | 0.22796 | printed | numerical data 4 |
| bf_1 | distance from the last surface to the image | position 1 | 3.5 | mm | 0.2 | printed | numerical data 4, d_1 |
| bf_2 | distance from the last surface to the image | position 2 | 3.5 | mm | 0.2 | printed | numerical data 4, d_1 |
| bf_3 | distance from the last surface to the image | position 3 | 3.5 | mm | 0.2 | printed | numerical data 4, d_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three positions are the printed eye settings of +1, -0.5, -3 dioptres. The object distance is
  1000 / dioptres. At all three the light meets on the focusing screen within 0.02 mm.
- Stop: the pupil of the eye, at the printed distance of 23 mm behind the last lens.
- Field: Y = 21.9 mm is the printed half diagonal of the picture on the focusing screen.
- Space d_6, the thickness of the second lens from the prism, is printed 4.02 and is taken as 4.2.
  With 4.02 the focal lengths are 2.3 to 2.7 % too long and the eye settings 0.4 to 0.6 dioptres
  off; with 4.2 all three focal lengths and all three settings come out, within 0.05 % and 0.01
  dioptres. It is not known if other numbers are wrong too: the printed focal lengths of the three
  lenses (39.25, 36.83, -18.06) differ by 0.5 to 3 % from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
