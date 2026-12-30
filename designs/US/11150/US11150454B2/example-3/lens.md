# Light field camera optics of a microscope, third example

- lens: US11150454B2/example-3
- source: US11150454B2
- example: Third example, in text.md
- type: microscope system
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.54607
- reading: AI

## Description

The camera side of a light field microscope by Olympus Corporation, from the patent "Microscope
pupil relay optical system and microscope device". This form is for an objective that makes its
image at a finite distance: the relay takes the light before the image. It pictures the pupil of the
objective on an outside plane, and a camera lens makes the image on an array of tiny lenses in front
of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number. The patent works with
  546.07 nm.

## System

- Object at a distance of -189.019 from surface 1. It is a virtual one: the light runs towards it.
- Stop: 180 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 20.46.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.9808 | 7 | 1.68893 / 31.08 |  |
| 2 | 27.6536 | 1.5072 | air |  |
| 3 | 29.0431 | 11 | 1.49700 / 81.55 |  |
| 4 | -32.9997 | 2.5 | 1.68893 / 31.08 |  |
| 5 | -92.8698 | 16.4761 | air |  |
| 6 | infinity | 4.3704 | 1.80518 / 25.43 |  |
| 7 | -59.6493 | 116.2472 | air |  |
| 8 | 22.6263 | 12 | 1.68893 / 31.08 |  |
| 9 | 18.101 | 11.5285 | air |  |
| 10 | -20.8339 | 11.3423 | 1.80518 / 25.43 |  |
| 11 | 33.6167 | 4.2808 | 1.43875 / 94.95 |  |
| 12 | -33.6167 | 0.2 | air |  |
| 13 | 52.2573 | 12 | 1.43875 / 94.95 |  |
| 14 | 1830.5649 | 6.1144 | air |  |
| 15 | -189.8306 | 3.4331 | 1.80518 / 25.43 |  |
| 16 | -38.9492 | 20.0379 | air |  |
| 17 | infinity | 6.25 | 1.56384 / 60.67 | stop, image of the pupil of the objective |
| 18 | infinity | 11 | air |  |
| 19 | 35.0232 | 5.5 | 1.49700 / 81.55 |  |
| 20 | -64.8748 | 4.5 | air |  |
| 21 | -50.5176 | 2 | 1.80100 / 34.97 |  |
| 22 | infinity | 41.989 | air |  |
| 23 | 62.6438 | 3 | 1.80518 / 25.43 |  |
| 24 | -77.4269 | 8.3202 | air |  |
| 25 | -26.963 | 2 | 1.80100 / 34.97 |  |
| 26 | 40.795 | 38.5908 | air |  |
| 27 | 88.3639 | 2.8 | 1.80518 / 25.43 |  |
| 28 | 57.3177 | 4.3 | air |  |
| 29 | 121.5478 | 5 | 1.49700 / 81.55 |  |
| 30 | -35.0232 | 23 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_camera | focal length of the camera lens, surfaces 19 to 30 |  | 180 | mm | 0.72 | printed | text |
| bf | paraxial image distance from the last surface |  | 23 | mm | 0.6 | printed | Third example, distance to the lens array |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the pupil of the objective as surface 1, so surface n here is surface n + 1
  there. The image of this pupil lies on surface 17.
- The image plane here is the front of the lens array. The patent goes on with one lens of the
  array, 0.045 mm wide: radius 0.5502, thickness 0.8, index 1.458, plane rear face, 0.6515 to the
  sensor. Its focal length is 1.2 mm.
- The patent prints focal lengths of 96.54 and 174.26 for the two groups of the pupil relay.
- The patent does not print where the objective alone would make its image. It is calculated here:
  189.0 behind surface 1, the place for which the image falls on the lens array at the printed
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
