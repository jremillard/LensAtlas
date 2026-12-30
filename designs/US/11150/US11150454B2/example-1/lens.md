# Light field camera optics of a microscope, first example

- lens: US11150454B2/example-1
- source: US11150454B2
- example: First example, in text.md
- type: microscope system
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.54607
- reading: AI

## Description

The camera side of a light field microscope by Olympus Corporation, from the patent "Microscope
pupil relay optical system and microscope device". A tube lens and a relay picture the pupil of the
objective on an outside plane, where an element that changes the light can stand. A camera lens then
makes the image on an array of tiny lenses, and each of these throws a small picture of the pupil on
the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number. The patent works with
  546.07 nm.

## System

- Object at infinity.
- Stop: 107 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 13.5.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.2797 | 8.25 | 1.48749 / 70.24 |  |
| 2 | -46.3398 | 3.0129 | 1.80100 / 34.97 |  |
| 3 | -133.0073 | 1.0398 | air |  |
| 4 | 62.4945 | 6 | 1.80100 / 34.97 |  |
| 5 | -62.6703 | 1.5 | 1.65412 / 39.68 |  |
| 6 | 38.1588 | 9.3728 | air |  |
| 7 | infinity | 23 | 1.51633 / 64.14 |  |
| 8 | infinity | 79.13 | air |  |
| 9 | -29.1265 | 3 | 1.51633 / 64.14 |  |
| 10 | -37.7186 | 1 | air |  |
| 11 | 162.5227 | 3 | 1.63980 / 34.47 |  |
| 12 | 48.6267 | 6.5 | 1.51633 / 64.14 |  |
| 13 | -50.9241 | 170.1219 | air |  |
| 14 | 51.3286 | 2.6 | 1.49700 / 81.55 |  |
| 15 | 215.1066 | 10 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.14 | stop, image of the pupil of the objective |
| 17 | infinity | 10 | air |  |
| 18 | 24.2804 | 3.0115 | 1.78472 / 25.68 |  |
| 19 | 47.9341 | 13.2756 | air |  |
| 20 | 28.3335 | 1.0272 | 1.63980 / 34.47 |  |
| 21 | 12.7677 | 3.1345 | air |  |
| 22 | 13.1581 | 6.4123 | 1.49700 / 81.55 |  |
| 23 | -20.3492 | 8.3922 | 1.78472 / 25.68 |  |
| 24 | 61.2789 | 31.4873 | air |  |
| 25 | -12.121 | 3.4473 | 1.63980 / 34.47 |  |
| 26 | -96.9333 | 13.7561 | air |  |
| 27 | -33.2466 | 4.4938 | 1.78472 / 25.68 |  |
| 28 | -25.3688 | 0.6925 | air |  |
| 29 | 9634.5724 | 3.996 | 1.78472 / 25.68 |  |
| 30 | -48.5903 | 47.3463 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | text |
| bf | paraxial focus from the last surface of the table |  | 47.3463 | mm | 0.6 | printed | First example, distance to the lens array |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the pupil of the objective as surface 1, so surface n here is surface n + 1
  there. The image of this pupil lies on surface 16.
- The image plane here is the front of the lens array. The patent goes on with one lens of the
  array, 0.045 mm wide: radius 0.9202, thickness 1.0, index 1.458, plane rear face, 1.4522 to the
  sensor. Its focal length is 1.2 mm.
- The patent prints focal lengths of 109.5 and 135.9 for the two groups of the pupil relay.
- The table was read by an AI from the text of the patent and traced before it was taken.
